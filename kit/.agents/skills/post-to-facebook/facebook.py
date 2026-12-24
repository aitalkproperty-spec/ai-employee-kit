#!/usr/bin/env python3
"""Talks to the student's Facebook Page, Instagram and ad account.

Used by three skills: post-to-facebook, run-ads, read-ads.

  post     put a saved caption and poster on the Page and Instagram
  compare  read the post back and compare it, word for word, with the saved caption
  delete   take that post away again, on both
  ad       build ONE WhatsApp ad, switched off
  on       switch one or more ads on (this spends money)
  off      switch an ad off
  ads      list the ads: type, budget, status, money spent, WhatsApp chats

Whatever changes something only shows what it WOULD do, until --live is added.
post, delete, ad and on refuse --live without --student-said "their GO, word for word", and post,
delete and ad refuse it for anything that was not shown to the student first, exactly like that.
The key is never printed. Only "delete" can take a post away, and nothing here can delete an ad.
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import html
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unicodedata
import urllib.parse
from decimal import Decimal

GRAPH = "https://graph.facebook.com/v27.0"  # ad calls are refused without a version
WAIT = 4  # seconds between two looks at a picture Instagram is still fetching
CAMPAIGN = "WhatsApp (AI Employee)"
LOOK = 15  # seconds a student needs at least to look at what was shown and to say GO
GO = re.compile(r"\b(go|yes|ok|okay)\b|可以|好|确定|同意", re.I)
NOT_GO = re.compile(r"不|别|別|等|先|没|沒|未|取消|\b(no|not|wait|stop|later|hold|never|cancel|cannot|dont|cant|wont)\b|n't", re.I)
DAY, HOUR = 24 * 3600, 3600  # how long a preview counts, and how long the GO for a new ad also switches it on
STOP_HERE = ("STOP HERE. The student has not seen this yet. Put it in your answer, ask for GO, and end your answer. What they said before "
             "(post it, delete it, a choice like 1, do the work directly) is not a GO. After their GO, run the same line again with: "
             '--live --student-said "their words, exactly"')
HYPERFRAMES = "hyperframes@0.10.65"  # draws the preview; tried in Codex Cloud before it is changed
LANGUAGES = {"all": None, "english": [6, 24], "chinese": [20, 21, 22]}  # Facebook's own numbers
CHAT = "onsite_conversion.messaging_conversation_started_7d"
TYPES = {"OUTCOME_ENGAGEMENT": "Engagement", "OUTCOME_LEADS": "Leads", "OUTCOME_TRAFFIC": "Traffic",
         "OUTCOME_AWARENESS": "Awareness", "OUTCOME_SALES": "Sales", "OUTCOME_APP_PROMOTION": "App promotion"}
STATUS = {"ACTIVE": "running", "PAUSED": "switched off", "CAMPAIGN_PAUSED": "switched off", "ADSET_PAUSED": "switched off",
          "PENDING_REVIEW": "in review", "IN_PROCESS": "in review", "PREAPPROVED": "in review",
          "DISAPPROVED": "rejected by Facebook", "PENDING_BILLING_INFO": "waiting for a payment card",
          "WITH_ISSUES": "has a problem", "ARCHIVED": "archived"}
_keys: set[str] = set()


class Stop(Exception):
    """Something the student has to know. Nothing more is done after it."""


class FacebookError(Stop):
    def __init__(self, err: dict):
        self.subcode = err.get("error_subcode")
        said = " ".join(str(err[k]) for k in ("error_user_title", "error_user_msg", "message") if err.get(k))
        super().__init__(f"Facebook said: {said} (code {err.get('code')}, {self.subcode or 'no subcode'})")


def say(text: str = "") -> None:
    for key in _keys:
        text = text.replace(key, "[key]")
    print(re.sub(r"EAA[A-Za-z0-9]{20,}", "[key]", text))


# ------------------------------------------------------------ calling Facebook
def _curl(url: str, key: str, form: dict | None, file: tuple[str, str] | None, delete: bool = False) -> dict:
    def line(option: str, value: str) -> str:
        for a, b in (("\\", "\\\\"), ('"', '\\"'), ("\n", "\\n"), ("\r", "\\r"), ("\t", "\\t")):
            value = value.replace(a, b)
        return f'{option} = "{value}"'

    # The settings go in through stdin, so the key is in no command line.
    config = ["silent", "show-error", "max-time = 120", line("url", url), line("header", f"Authorization: Bearer {key}")]
    if delete:
        config.append(line("request", "DELETE"))
    for name, value in (form or {}).items():
        config.append(line("form-string", f"{name}={value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)}"))
    if file:
        config.append(line("form", f"{file[0]}=@{file[1]};type=image/jpeg"))
    done = subprocess.run(["curl", "--config", "-"], input="\n".join(config).encode("utf-8"), capture_output=True)
    if done.returncode:
        raise ConnectionError(done.stderr.decode("utf-8", "replace").strip())
    try:
        answer = json.loads(done.stdout)
    except ValueError:
        raise Stop("Facebook's answer could not be read: " + done.stdout.decode("utf-8", "replace")[:300]) from None
    if "error" in answer:
        raise FacebookError(answer["error"])
    return answer


def get(path: str, key: str, **params) -> dict:
    query = {k: v if isinstance(v, str) else json.dumps(v) for k, v in params.items()}
    url = f"{GRAPH}/{path}?{urllib.parse.urlencode(query)}"
    try:
        return _curl(url, key, None, None)
    except ConnectionError:
        pass  # reading twice does no harm
    try:
        return _curl(url, key, None, None)
    except ConnectionError as e:
        raise Stop(f"Could not reach Facebook: {e}. Is graph.facebook.com on the environment's allowed domains (lesson 4)?") from None


def get_all(path: str, key: str, **params) -> list[dict]:
    rows, after = [], {}
    while True:
        answer = get(path, key, limit="100", **params, **after)
        rows += answer.get("data", [])
        if "next" not in answer.get("paging", {}):
            return rows
        after = {"after": answer["paging"]["cursors"]["after"]}


def send(path: str, key: str, form: dict, file: tuple[str, str] | None = None) -> dict:
    try:
        return _curl(f"{GRAPH}/{path}", key, form, file)
    except ConnectionError as e:
        raise Stop(f"The connection broke while sending: {e}. It may have gone through. "
                   "Run the same command again: it looks first, so nothing is done twice.") from None


# ------------------------------------------------------------------ who is who
def key() -> str:
    value = os.environ.get("FACEBOOK_TOKEN", "")
    if not value:
        raise Stop("FACEBOOK_TOKEN is not here. The key from lesson 4 is missing in the Personal vault or in this environment.")
    _keys.add(value)
    return value


def note_of(a, *more) -> pathlib.Path:
    """Where it is noted that exactly this was shown: the same words, the same picture, the same settings."""
    what = {k: str(v) for k, v in vars(a).items() if k not in ("live", "student_said", "caption_file", "image")}
    picture = pathlib.Path(a.image).read_bytes() if getattr(a, "image", None) else b""
    whole = json.dumps([what, *more], ensure_ascii=False, sort_keys=True).encode("utf-8") + picture
    return pathlib.Path(tempfile.gettempdir(), "shown-to-the-student-" + hashlib.sha256(whole).hexdigest()[:24])


def seconds_since(note: pathlib.Path) -> float:
    """Seconds since the note was written; a very long time when there is none."""
    return time.time() - float(note.read_text(encoding="utf-8")) if note.is_file() else float("inf")


def shown(a, *more) -> None:
    note_of(a, *more).write_text(str(time.time()), encoding="utf-8")
    say(STOP_HERE)


def agreed(a, *more) -> pathlib.Path:
    """The note of what was shown. It is thrown away when everything is done, so one GO works once."""
    note = note_of(a, *more)
    if seconds_since(note) > DAY:
        raise Stop("The student has not seen this, or something changed since. Nothing was done. Run the same line without --live, "
                   "show them the result, ask for GO and end your answer.")
    if seconds_since(note) < LOOK:
        raise Stop(f"This was made only {seconds_since(note):.0f} seconds ago, so the student cannot have looked at it. Nothing was done. "
                   "Show it to them now, ask for GO and end your answer.")
    return note


def built_note(number: str) -> pathlib.Path:
    return pathlib.Path(tempfile.gettempdir(), f"built-after-a-go-{number}")


def need_go(a) -> None:
    said = unicodedata.normalize("NFKC", a.student_said or "").replace("\u2019", "'").strip()
    if not said:
        raise Stop('Nothing was done. --live needs --student-said "the GO of the student, word for word", from the message they sent after they saw it.')
    if not GO.search(said) or NOT_GO.search(said):
        raise Stop(f"\"{said}\" is not a GO. Nothing was done. Show the student what will happen, ask for GO, and end your answer.")


def pick(rows: list[dict], wanted: str | None, what: str, option: str) -> dict:
    found = [r for r in rows if not wanted or wanted in (r["name"], r["id"])]
    if len(found) == 1:
        return found[0]
    names = ", ".join(r["name"] for r in rows) or "none"
    raise Stop(f"Which {what}? The key can reach: {names}. Ask the student, then add {option} \"name\".")


def my_page(wanted: str | None) -> dict:
    fields = "id,name,access_token,instagram_business_account{id,username}"
    page = pick(get_all("me/accounts", key(), fields=fields), wanted, "Facebook Page", "--page")
    if not page.get("access_token"):
        raise Stop(f"The key may not work for the Page {page['name']}. Check lesson 4: the Page is given to the system user.")
    _keys.add(page["access_token"])
    return page


def my_account(wanted: str | None) -> dict:
    return pick(get_all("me/adaccounts", key(), fields="id,name,currency"), wanted, "ad account", "--account")


# ------------------------------------------------------------- words, pictures
def words(path: str) -> str:
    # A Google Doc saved as text turns every bullet into "* " and one empty line into two. Give back what the student saw.
    text = tidy(pathlib.Path(path).read_text(encoding="utf-8-sig"))
    return re.sub(r"\n{3,}", "\n\n", re.sub(r"^\* ", "• ", text, flags=re.M))


def tidy(text: str) -> str:
    """Only line endings and empty space at the two ends; every word stays."""
    return unicodedata.normalize("NFC", text.replace("\r\n", "\n")).strip()


def size(path: str) -> tuple[int, int]:
    done = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                           "-of", "csv=p=0:s=x", str(path)], capture_output=True, text=True)
    if done.returncode:
        raise Stop(f"The picture could not be opened: {path}")
    width, height = done.stdout.strip().split("x")[:2]
    return int(width), int(height)


def as_jpeg(path: str, folder: str) -> str:
    out = pathlib.Path(folder, "poster.jpg").as_posix()  # Instagram takes JPEG only
    done = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(path), "-q:v", "2", out], capture_output=True, text=True)
    if done.returncode:
        raise Stop(f"The picture could not be turned into JPEG: {done.stderr.strip()}")
    return out


def preview_page(page: dict, text: str, headline: str | None = None) -> str:
    """The page that shows how a post (or, with a headline, an ad) will look on Facebook and Instagram."""
    ig = (page.get("instagram_business_account") or {}).get("username")
    out = pathlib.Path(__file__).with_name("preview.html").read_text(encoding="utf-8")
    out = re.sub(r"<!-- What a post.*?-->", "", out, flags=re.S)
    for part, keep in (("AD", headline is not None), ("INSTA", bool(ig))):
        out = re.sub(rf"<!-- IF {part} -->(.*?)<!-- END {part} -->", r"\1" if keep else "", out, flags=re.S)
    under = "Sponsored" if headline is not None else "Just now"
    fill = {"PAGE": page["name"], "LETTER": page["name"][:1].upper(), "UNDER": under, "WORDS": text, "HEADLINE": headline or "",
            "IGNAME": ig or "", "IGLETTER": (ig or "")[:1].upper(), "IGUNDER": "Sponsored" if headline is not None else ""}
    return re.sub(r"\{\{(\w+)\}\}", lambda m: html.escape(fill[m.group(1)], quote=False), out)


def preview(page: dict, text: str, image: str, headline: str | None = None, name: str = "") -> None:
    """Makes preview.png (an ad: preview-<its name>.png) in the working folder. Without it the student still gets the words and the poster."""
    out = pathlib.Path("-".join(["preview", *re.findall(r"\w+", name)]) + ".png").resolve()
    try:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
            as_jpeg(image, folder)
            if re.search(r"[\u3400-\u9fff]", text + (headline or "")):
                chinese_letters(folder)
            pathlib.Path(folder, "index.html").write_text(preview_page(page, text, headline), encoding="utf-8")
            shutil.copyfile(snapshot(folder), out)
        say(f"Preview: {out}\nShow this picture in the chat, not only its path: it is what people will see.")
    except (OSError, subprocess.SubprocessError, StopIteration) as e:
        say(f"No preview picture could be made ({type(e).__name__}). Show the student the poster and the words below.")


def snapshot(folder: str) -> pathlib.Path:
    """A picture of folder/index.html, made with HyperFrames like the posters.

    In Codex Cloud chromium by itself hangs when it is asked for a picture (tried 2026-12-23).
    The caches go to a folder that can be written, see make-poster. It is somebody else's program:
    always the same version, and it never gets the key or any other secret.
    """
    room = "/tmp/hf"
    open_ones = {k: v for k, v in os.environ.items() if not re.search("TOKEN|SECRET|PASSWORD|KEY", k.upper())}
    env = {"HYPERFRAMES_BROWSER_PATH": "/usr/bin/chromium", **open_ones, "XDG_CACHE_HOME": room}
    subprocess.run([shutil.which("npx") or "npx", "--yes", "--cache", f"{room}/npm", HYPERFRAMES, "snapshot", ".", "--at", "0", "--no-end", "-o", "out"],
                   cwd=folder, env=env, capture_output=True, timeout=240, check=True)
    return next(pathlib.Path(folder, "out").rglob("*.png"))


def chinese_letters(folder: str) -> None:
    try:
        if subprocess.run(["fc-list", ":lang=zh"], capture_output=True).stdout.strip():
            return
    except OSError:
        return  # no fc-list: a computer with its own letters
    subprocess.run(["curl", "-fsSL", "--max-time", "60", "https://raw.githubusercontent.com/google/fonts/main/ofl/notosanssc/NotoSansSC%5Bwght%5D.ttf",
                    "-o", str(pathlib.Path(folder, "chinese.ttf"))], capture_output=True)


def rm(sen) -> str:
    return f"RM {Decimal(sen) / 100:,.2f}"


# ---------------------------------------------------------- post, then compare
def fb_posts(page: dict) -> list[dict]:
    return get(f"{page['id']}/published_posts", page["access_token"], limit="25",
               fields="id,message,permalink_url,created_time,attachments{media,target}").get("data", [])


def ig_posts(page: dict) -> list[dict]:
    return get(f"{page['instagram_business_account']['id']}/media", page["access_token"], limit="25",
               fields="id,caption,permalink,timestamp").get("data", [])


def same(rows: list[dict], field: str, text: str) -> dict | None:
    return next((r for r in rows if tidy(r.get(field, "")) == text), None)


def post(a) -> int:
    text, page = words(a.caption_file), my_page(a.page)
    ig = page.get("instagram_business_account")
    width, height = size(a.image)
    if ig and not 0.8 <= width / height <= 1.91:
        raise Stop(f"Instagram would refuse this picture ({width} x {height}): it takes 4:5 (1080 x 1350) up to 1.91:1. Nothing was posted.")
    on_fb = same(fb_posts(page), "message", text)
    on_ig = same(ig_posts(page), "caption", text) if ig else None

    say(f"Facebook Page: {page['name']}" + (f" (already posted: {on_fb['permalink_url']})" if on_fb else ""))
    if ig:
        say(f"Instagram: @{ig['username']}" + (f" (already posted: {on_ig['permalink']})" if on_ig else ""))
    else:
        say("Instagram: no Instagram account is linked to this Page, so only Facebook.")
    if not a.live:
        preview(page, text, a.image)
        say(f"Picture: {a.image} ({width} x {height})\nCaption:\n{text}\n\nNOTHING WAS POSTED.")
        shown(a, page["id"], text)
        return 0
    note = agreed(a, page["id"], text)

    with tempfile.TemporaryDirectory() as folder:
        if on_fb:
            photo = on_fb["attachments"]["data"][0]["target"]["id"]
        else:
            made = send(f"{page['id']}/photos", page["access_token"], {"caption": text, "published": "true"},
                        ("source", as_jpeg(a.image, folder)))
            photo = made["id"]
            say("Facebook: posted " + get(made["post_id"], page["access_token"], fields="permalink_url")["permalink_url"])
    if ig and not on_ig:
        try:
            say("Instagram: posted " + to_instagram(page, photo, text))
        except Stop as e:
            say(f"Instagram: NOT posted. {e}\nFacebook is done. Run the same command again: it will only do Instagram.")
            return 1
    note.unlink(missing_ok=True)
    return 0


def delete(a) -> int:
    text, page = words(a.caption_file), my_page(a.page)
    found = [("Facebook", same(fb_posts(page), "message", text), "permalink_url")]
    if page.get("instagram_business_account"):
        found.append(("Instagram", same(ig_posts(page), "caption", text), "permalink"))
    if not any(row for _, row, _ in found):
        raise Stop("There is no post found with these words in the last 25. Nothing was deleted.")
    these = [row["id"] for _, row, _ in found if row]
    note = agreed(a, these) if a.live else None
    bad = 0
    for name, row, link in found:
        if not row:
            say(f"{name}: no post with these words.")
        elif not a.live:
            say(f"{name}: would delete {row[link]}")
        else:
            try:
                _curl(f"{GRAPH}/{row['id']}", page["access_token"], None, None, delete=True)
                say(f"{name}: DELETED {row[link]}")
            except (Stop, ConnectionError) as e:
                bad = 1
                say(f"{name}: NOT deleted. {e}\n  The student does it on the phone: open {row[link]}, press the three dots, Delete.")
    if not a.live:
        say("NOTHING WAS DELETED. It cannot be brought back, so tell the student that and show both links.")
        shown(a, these)
    elif not bad:
        note.unlink(missing_ok=True)
    return bad


def to_instagram(page: dict, photo: str, text: str) -> str:
    # Instagram fetches the picture from a public address; Facebook's own copy has one.
    token, ig = page["access_token"], page["instagram_business_account"]["id"]
    biggest = max(get(photo, token, fields="images")["images"], key=lambda i: i["width"])
    box = send(f"{ig}/media", token, {"image_url": biggest["source"], "caption": text})["id"]
    for _ in range(30):
        state = get(box, token, fields="status_code,status")
        if state["status_code"] == "FINISHED":
            break
        if state["status_code"] in ("ERROR", "EXPIRED"):
            raise Stop(f"Instagram could not use the picture: {state.get('status', state['status_code'])}")
        time.sleep(WAIT)
    else:
        raise Stop("Instagram is still fetching the picture after two minutes.")
    done = send(f"{ig}/media_publish", token, {"creation_id": box})["id"]
    return get(done, token, fields="permalink")["permalink"]


def compare(a) -> int:
    text, page = words(a.caption_file), my_page(a.page)
    sides = [("Facebook", fb_posts(page), "message", "permalink_url")]
    if page.get("instagram_business_account"):
        sides.append(("Instagram", ig_posts(page), "caption", "permalink"))
    bad = 0
    for name, rows, field, link in sides:
        near = max(rows, key=lambda r: difflib.SequenceMatcher(None, text, tidy(r.get(field, "")), autojunk=False).ratio(), default=None)
        there = tidy(near.get(field, "")) if near else ""
        if difflib.SequenceMatcher(None, text, there, autojunk=False).ratio() < 0.5:
            say(f"{name}: no post found with these words in the last 25.")
            bad = 1
        elif there == text:
            say(f"{name}: SAME, every word. {near[link]}")
        else:
            bad = 1
            say(f"{name}: DIFFERENT. {near[link]}")
            for row in difflib.ndiff(text.split("\n"), there.split("\n")):
                if row[0] in "-+":
                    say(f"  {'saved ' if row[0] == '-' else 'posted'}: {row[2:]}")
        if near and name == "Facebook" and a.image and there:
            image = near["attachments"]["data"][0]["media"]["image"]
            width, height = size(a.image)
            whole = abs(image["width"] / image["height"] - width / height) < 0.02
            say("  picture: " + ("whole, not cropped." if whole else "CROPPED or another picture, look at it."))
            bad = bad or not whole
    say("The student still looks with their own eyes: price and size, WhatsApp number, whole poster (on Instagram too).")
    return int(bad)


# --------------------------------------------------------------------- the ads
AD_FIELDS = "id,name,status,effective_status,campaign{id,name,objective,status,daily_budget},adset{id,name,status,daily_budget}"


def regions(names: list[str]) -> list[dict]:
    out = []
    for name in names:
        rows = get("search", key(), type="adgeolocation", location_types=["region"], country_code="MY", q=name).get("data", [])
        rows = [r for r in rows if r.get("country_code") == "MY"]
        exact = next((r for r in rows if r["name"].casefold() == name.casefold()), None)
        if not exact:
            near = ", ".join(r["name"] for r in rows) or "nothing"
            raise Stop(f"Facebook has no area in Malaysia called \"{name}\". It offers: {near}. Ask the student, do not guess.")
        out.append({"key": exact["key"], "name": exact["name"]})
    return out


def ages(text: str) -> list[int]:
    found = re.fullmatch(r"(\d\d)\s*-\s*(\d\d)", text.strip())
    low, high = (int(x) for x in found.groups()) if found else (0, 0)
    if not 18 <= low < high <= 65:
        raise Stop(f"The age \"{text}\" does not work. Write it like 25-65, from 18 up to 65.")
    return [low, high]


def whatsapp(page: dict) -> str:
    try:
        info = get(page["id"], page["access_token"], fields="has_whatsapp_number,has_whatsapp_business_number,whatsapp_number")
    except FacebookError:
        return "could not check whether WhatsApp is linked to the Page; the student looks in the Page's settings"
    if not any(info.get(f) for f in ("has_whatsapp_number", "has_whatsapp_business_number", "whatsapp_number")):
        raise Stop(f"No WhatsApp number is linked to the Page {page['name']}. The student links it first: "
                   "the Page's Settings, Linked accounts, WhatsApp (a WhatsApp Business number).")
    return "linked to the Page"


def ad(a) -> int:
    text, page, account = words(a.caption_file), my_page(a.page), my_account(a.account)
    if account["currency"] != "MYR":
        raise Stop(f"The ad account {account['name']} works in {account['currency']}, not in ringgit. Nothing was built.")
    size(a.image)
    age = ages(a.age)
    where, budget, linked = regions(a.area), int(Decimal(a.daily_rm) * 100), whatsapp(page)
    if any(x["name"] == a.name for x in get_all(f"{account['id']}/ads", key(), fields="id,name")):
        raise Stop(f"An ad called \"{a.name}\" is already there. Look with: ads. Nothing was built.")
    area = " + ".join(r["name"] for r in where) + ("" if a.language == "all" else f", {a.language}")  # another language, another ad set
    campaign = next((c for c in get_all(f"{account['id']}/campaigns", key(), fields="id,name") if c["name"] == CAMPAIGN), None)
    adset = next((s for s in get_all(f"{account['id']}/adsets", key(), fields="id,name,campaign_id,daily_budget,targeting")
                  if campaign and s["campaign_id"] == campaign["id"] and s["name"] == area), None)
    if adset:
        if int(adset["daily_budget"]) != budget:
            raise Stop(f"The ads for {area} already share {rm(adset['daily_budget'])} a day. A new ad joins them and uses the same money. "
                       "Tell the student, then use that amount.")
        if {r["key"] for r in adset["targeting"].get("geo_locations", {}).get("regions", [])} != {r["key"] for r in where}:
            raise Stop(f"The ad set \"{area}\" was changed to other areas in Ads Manager. Ask the student which areas are right.")

    say(f"Ad account: {account['name']}\nPage: {page['name']}\nWhatsApp: {linked}\nType: Engagement, people WhatsApp the student")
    say(f"Area: {' + '.join(r['name'] for r in where)}\nAge: {age[0]} to {age[1]}, a hint for Facebook\nLanguages: {a.language}\nBudget: {rm(budget)} a day, " + ("shared with the ads already in this area" if adset else "until somebody switches it off"))
    say(f"Ad: {a.name}\nHeadline: {a.headline}\nThe customer's first message: {a.ready_message}\nWelcome: {a.greeting}\nCaption:\n{text}\n")
    if not a.live:
        preview(page, text, a.image, a.headline, a.name)
        say("NOTHING WAS BUILT.")
        shown(a, page["id"], account["id"], text)
        return 0
    note = agreed(a, page["id"], account["id"], text)

    act, mine = account["id"], key()
    if not campaign:
        campaign = send(f"{act}/campaigns", mine, {
            "name": CAMPAIGN, "objective": "OUTCOME_ENGAGEMENT", "status": "PAUSED", "special_ad_categories": [],
            "is_adset_budget_sharing_enabled": "false"})
    if not adset:
        adset = make_adset(act, {
            "name": area, "campaign_id": campaign["id"], "status": "PAUSED", "daily_budget": str(budget),
            "billing_event": "IMPRESSIONS", "optimization_goal": "CONVERSATIONS", "destination_type": "WHATSAPP",
            "bid_strategy": "LOWEST_COST_WITHOUT_CAP", "promoted_object": {"page_id": page["id"]},
            "targeting": {"geo_locations": {"regions": [{"key": r["key"]} for r in where]}, "age_range": age,
                          **({"locales": LANGUAGES[a.language]} if LANGUAGES[a.language] else {}),
                          "targeting_automation": {"advantage_audience": 1}}})
    with tempfile.TemporaryDirectory() as folder:
        images = send(f"{act}/adimages", mine, {}, ("filename", as_jpeg(a.image, folder)))["images"]
    story = {"page_id": page["id"], "link_data": {
        "link": "https://api.whatsapp.com/send", "message": text, "name": a.headline, "image_hash": next(iter(images.values()))["hash"],
        "call_to_action": {"type": "WHATSAPP_MESSAGE", "value": {"app_destination": "WHATSAPP"}},
        "page_welcome_message": json.dumps({
            "type": "VISUAL_EDITOR", "version": 2, "landing_screen_type": "welcome_message", "media_type": "text",
            "text_format": {"customer_action_type": "autofill_message", "message": {
                "autofill_message": {"content": a.ready_message}, "text": a.greeting}}}, ensure_ascii=False)}}
    if page.get("instagram_business_account"):
        story["instagram_user_id"] = page["instagram_business_account"]["id"]
    creative = send(f"{act}/adcreatives", mine, {"name": a.name, "object_story_spec": story})["id"]
    made = send(f"{act}/ads", mine, {"name": a.name, "adset_id": adset["id"], "creative": {"creative_id": creative}, "status": "PAUSED"})["id"]
    say(f"BUILT and switched OFF. It costs nothing now. Ad number: {made}\n"
        f"The student looks at it in Ads Manager: https://adsmanager.facebook.com/adsmanager/manage/ads?act={act.removeprefix('act_')}")
    try:
        say("Facebook's own preview of it: " + get(made, mine, fields="preview_shareable_link")["preview_shareable_link"])
    except (Stop, KeyError):
        pass  # the ad is built all the same; the preview picture was shown before
    note.unlink(missing_ok=True)
    built_note(made).write_text(str(time.time()), encoding="utf-8")
    return 0


def make_adset(act: str, form: dict) -> dict:
    try:
        return send(f"{act}/adsets", key(), form)
    except FacebookError as e:
        if e.subcode not in (3858634, 3858636):  # Malaysia: who the advertiser is, who pays
            raise
        asked = e
    for old in get_all(f"{act}/adsets", key(), fields="id,regional_regulation_identities"):
        who = old.get("regional_regulation_identities") or {}
        if who.get("universal_beneficiary") and who.get("universal_payer"):
            return send(f"{act}/adsets", key(), {**form, "regional_regulated_categories": ["MALAYSIA_UNIVERSAL"],
                        "regional_regulation_identities": {k: who[k] for k in ("universal_beneficiary", "universal_payer")}})
    raise Stop(f"{asked}\n1. The student does this once, on a computer (lesson 2 shows it): Ads Manager, the menu (All tools), Advertising settings, "
               "Verifications and ad transparency, Default advertiser and payer, Set default, their own verified name, Save. Then run the same command again.\n"
               "2. If that is done already and Facebook still refuses: the student makes one small ad by hand in Ads Manager (Create, Engagement, their own "
               "verified name as advertiser and payer, Publish) and switches it off at once. Then run the same command again: the advertiser is read from that "
               "ad, for this ad and every later one.")


def on(a) -> int:
    ours = [get(number, key(), fields=AD_FIELDS) for number in a.ad]
    camp = ours[0]["campaign"]
    if any(x["campaign"]["id"] != camp["id"] for x in ours):
        raise Stop("These ads are not in the same campaign. Switch them on one by one. Nothing was switched on.")
    ids, sets = {x["id"] for x in ours}, {x["adset"]["id"]: x["adset"] for x in ours}
    account = my_account(a.account)
    awake = [x for x in get_all(f"{account['id']}/ads", key(), fields=AD_FIELDS) if x["campaign"]["id"] == camp["id"]
             and (x["id"] in ids or (x["status"] == "ACTIVE" and (x["adset"]["status"] == "ACTIVE" or x["adset"]["id"] in sets)))]
    budgets = {x["adset"]["id"]: int(x["adset"].get("daily_budget") or 0) for x in awake}
    unknown = [x["adset"]["name"] for x in awake if not camp.get("daily_budget") and not budgets[x["adset"]["id"]]]
    if unknown:
        raise Stop(f"\"{unknown[0]}\" would run too, and it has no daily budget, so the money per day is not known. Nothing was switched on. "
                   "The student looks at it in Ads Manager first: switch it off, or give it a daily budget.")
    total = int(camp.get("daily_budget", 0)) or sum(budgets.values())
    say("Switching on: " + ", ".join(x["name"] for x in ours))
    others = [x["name"] for x in awake if x["id"] not in ids]
    if others:
        say("Running together with that: " + ", ".join(others))
    say(f"All together, up to {rm(total)} a day, until somebody switches it off. Facebook adds the service tax on top.")
    if int(Decimal(a.total_daily_rm) * 100) != total:
        raise Stop(f"The student agreed to RM {a.total_daily_rm}, but it is {rm(total)} a day. Nothing was switched on. Tell the student and ask again.")
    if not a.live:
        say("NOTHING WAS SWITCHED ON.")
        shown(a, sorted(ids), total, sorted(x["id"] for x in awake))
        return 0
    fresh = [built_note(number) for number in ids]  # the GO for ads built just now counts for switching them on too, once
    if others or any(seconds_since(note) > HOUR for note in fresh):
        fresh.append(agreed(a, sorted(ids), total, sorted(x["id"] for x in awake)))
    for row in (camp, *sets.values(), *ours):  # the ads last: if something fails, they are still off
        send(row["id"], key(), {"status": "ACTIVE"})
    for note in fresh:
        note.unlink(missing_ok=True)
    for x in ours:
        now = get(x["id"], key(), fields=AD_FIELDS)["effective_status"]
        say(f"SWITCHED ON: {x['name']}. Facebook says: {STATUS.get(now, now)}.")
    return 0


def off(a) -> int:
    name = get(a.ad, key(), fields=AD_FIELDS)["name"]
    if not a.live:
        say(f"Would switch off: {name}. NOTHING WAS CHANGED. Add --live to do it.")
        return 0
    built_note(a.ad).unlink(missing_ok=True)
    send(a.ad, key(), {"status": "PAUSED"})
    say(f"SWITCHED OFF: {name}. The other ads were not touched.")
    return 0


def ads(a) -> int:
    account = my_account(a.account)
    fields = f"{AD_FIELDS},issues_info,ad_review_feedback,insights.date_preset({a.period}){{spend,impressions,actions,date_start,date_stop}}"
    rows = get_all(f"{account['id']}/ads", key(), fields=fields)
    unit = "RM" if account["currency"] == "MYR" else account["currency"]
    say(f"{account['name']}, period: {a.period.replace('_', ' ')}, read from Facebook just now")
    if not rows:
        say("There are no ads in this account.")
    for i, row in enumerate(sorted(rows, key=lambda r: r["effective_status"] != "ACTIVE"), 1):
        camp, adset, state = row["campaign"], row["adset"], row["effective_status"]
        daily = camp.get("daily_budget") or adset.get("daily_budget")
        budget = f"up to {unit} {Decimal(daily) / 100:,.2f} a day, shared in \"{adset['name']}\"" if daily else "no daily budget"
        say(f"\n{i}. {row['name']} (ad number {row['id']})")
        say(f"   type: {TYPES.get(camp.get('objective'), camp.get('objective'))} | status: {STATUS.get(state, state)} | budget: {budget}")
        say("   " + results(row, unit))
        for problem in row.get("issues_info", []):
            say(f"   problem: {problem.get('error_summary', '')} {problem.get('error_message', '')}")
        for reason in texts(row.get("ad_review_feedback")):
            say(f"   Facebook's reason: {reason}")
    return 0


def results(row: dict, unit: str) -> str:
    data = row.get("insights", {}).get("data")
    if not data:
        return "no numbers yet: this ad has not run in this period"
    counts = {x["action_type"]: int(x["value"]) for x in data[0].get("actions", [])}
    leads = row["campaign"].get("objective") == "OUTCOME_LEADS"
    n, spent = counts.get("lead" if leads else CHAT, 0), Decimal(data[0]["spend"])
    each = f" | {unit} {spent / n:,.2f} each" if n else ""
    return f"spent {unit} {spent:,.2f} | {'leads' if leads else 'WhatsApp chats'} {n}{each} | {data[0]['date_start']} to {data[0]['date_stop']}"


def texts(x) -> list[str]:
    if isinstance(x, str):
        return [x]
    return [t for v in (x.values() if isinstance(x, dict) else x or []) for t in texts(v)]


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="do", required=True)

    def command(name, *options, live=True, many=("--area",)):
        c = sub.add_parser(name)
        for option in options:
            c.add_argument(option, required=True, **({"action": "append"} if option in many else {}))
        if live:
            c.add_argument("--live", action="store_true", help="really do it; only after the student's GO")
            c.add_argument("--student-said", help="the student's GO, word for word, sent after they saw the result of the same line without --live")
        return c

    for name, live in (("post", True), ("compare", False)):
        c = command(name, "--caption-file", live=live)
        c.add_argument("--image", required=name == "post")
        c.add_argument("--page")
    command("delete", "--caption-file").add_argument("--page")
    c = command("ad", "--caption-file", "--image", "--name", "--headline", "--daily-rm", "--area", "--ready-message", "--greeting")
    c.add_argument("--page")
    c.add_argument("--account")
    c.add_argument("--age", default="25-65")
    c.add_argument("--language", default="all", choices=LANGUAGES)
    command("on", "--ad", "--total-daily-rm", many=("--ad",)).add_argument("--account")
    command("off", "--ad")
    c = command("ads", live=False)
    c.add_argument("--account")
    c.add_argument("--period", default="maximum", choices=["maximum", "today", "yesterday", "last_7d", "last_30d"])
    a = p.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        if a.do in ("post", "delete", "ad", "on") and a.live:  # switching off never waits
            need_go(a)
        return {"post": post, "compare": compare, "delete": delete, "ad": ad, "on": on, "off": off, "ads": ads}[a.do](a)
    except Stop as e:
        say(str(e))
        return 1


if __name__ == "__main__":
    sys.exit(main())
