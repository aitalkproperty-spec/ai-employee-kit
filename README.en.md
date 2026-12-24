# AI Employee Kit (Codex Cloud)

中文：[README.md](README.md)

For agents who sell and rent industrial property. Once it is set up, your Codex (in the Cloud, so it works with your computer off and takes orders from your phone) will:

- get to know you, your business and the look you like first;
- help you plan strategy the "think first, then act" way;
- take the listing you copied from WhatsApp and write the caption and make the poster for it; it can make short videos too;
- skip unnecessary code, so you use less of your allowance (Usage);
- save final versions word for word in your Google Drive, and fetch them only when you need them.

You can talk to it in English or Chinese; it answers in your language.

## Before you start (use one Google account for everything)

We suggest you first open a Gmail just for your business and use it for everything below: once Google Drive is connected, the AI can see your whole Drive.

1. ChatGPT: sign up with Google and subscribe to Plus.
2. ChatGPT → Plugins → connect Google Drive (turn on Drive only).
3. GitHub: sign up for a free account with Google.
4. Turn on two-step verification for your ChatGPT account (it asks when you connect GitHub): install Google Authenticator on your phone and scan the QR code on your computer.

## Set it up

1. On GitHub, create a new project named exactly `ai-employee` (the fixed paragraphs below use this name). Choose **Private** and turn on Add README.
2. ChatGPT settings → Codex Cloud → Create environment → Connect GitHub → on GitHub choose **Only select repositories** and pick only this project → back in ChatGPT, tick this project → Get started.
3. It opens a setup chat and runs a check by itself (on Astra). When the check is done, press the model button below, choose GPT-6.2 Sol and drag the effort until it says High, then paste this paragraph and send it:

```
Please open https://github.com/aitalkproperty-spec/ai-employee-kit, read SETUP.md, and follow it to install the AI Employee Kit in this environment. Before each step, tell me in simple English what you are going to do.
```

   If it says a download failed, reply "Please try the download again." once. If it still fails, post a screenshot in the course website's Q&A section.

4. When it is done, press "Save and publish".
5. Let it look up places (before it writes a post, it checks which clients suit the area): ChatGPT settings → Codex Cloud → the three dots next to ai-employee → Edit → scroll down to Additional allowed domains and press the pencil → paste the whole list below → Save → press Save once more on the page. These are all public websites; it can't open anything that isn't on the list.

```text
html.duckduckgo.com
nominatim.openstreetmap.org
overpass-api.de
en.wikipedia.org
www.mida.gov.my
www.pka.gov.my
www.llm.gov.my
www.mbsa.gov.my
www.jpj.gov.my
www.mot.gov.my
open.dosm.gov.my
www.doe.gov.my
www.westportsholdings.com
www.northport.com.my
www.plus.com.my
research.jllapsites.com
www.knightfrank.com.my
www.cbre-wtw.com.my
www.savills.com.my
www.rahim-co.com
realestateasia.com
www.thestar.com.my
www.bernama.com
www.malaymail.com
www.freemalaysiatoday.com
paultan.org
www.edgeprop.my
www.starproperty.my
```

6. Start a new chat in this environment, choose the model GPT-6.2 Sol and set its effort to High, paste this "Get to know me" paragraph and send it (if you only type "Get to know me", it often treats it as small talk):

```
Get to know me. First read AGENTS.md in the ai-employee project, then follow ai-employee/.agents/skills/get-to-know-me/SKILL.md: set up the Google Drive folders first, then ask me one question at a time.
```

## Put your two AI employees to work: Manager and Executive

Once My Profile is saved, open two chats and keep using these two.

1. New chat → choose your environment → model GPT-6.2 Sol, effort High → paste this → it replies that it's ready. In the left sidebar, press "⋯" next to this chat → Rename → **Manager**.

```
You are my Manager, my AI employee for thinking work. First read AGENTS.md in the ai-employee project. Then read My Profile in the AI-Employee folder of my Google Drive. Your jobs: strategy, ad plans, captions, posters, and working out why ads don't bring real buyers. Reply in one short line that you're ready, then wait for my work.
```

2. Another new chat → choose your environment → model GPT-6.1 Terra, effort High → paste this → "⋯" → Rename → **Executive**.

```
You are my Executive, my AI employee for work that's already decided. First read AGENTS.md in the ai-employee project. Then read My Profile in the AI-Employee folder of my Google Drive. Your jobs: posting, translating, fixing typos, putting listings into one format, getting saved work out of AI-Employee, and checking ad results. Do the work directly; ask only if something is missing. Reply in one short line that you're ready, then wait for my work.
```

## Every day

- On your phone: ChatGPT app → Codex → open **Manager** or **Executive** from your chats.
- Find **Manager** or **Executive** in the left sidebar and give it the work: thinking goes to Manager, work that's already decided goes to Executive.
- If you start a fresh Manager or Executive chat (say the old one got too long), check the model and effort, then paste its paragraph above again. For any other new chat, paste this line first, then give the task (without it, it often ignores the kit's rules):

  ```
  First read AGENTS.md in the ai-employee project.
  ```

- When something is final, say "Show it to me, then save it to the AI-Employee folder in my Google Drive" (if you only say "save it", it may end up somewhere else). To use it again, say "Get … out" or "Find my …". Everything is in the AI-Employee folder in Google Drive, so you can open it on your phone.

## Updating

1. ChatGPT settings → Codex Cloud → the "⋯" next to your environment → **Continue setup**.
2. It opens a setup chat. When it is ready, paste this and send it:

```
Please open https://github.com/aitalkproperty-spec/ai-employee-kit, read UPDATE.md, and update my kit.
```

3. When it is done, press "Save and publish". **Don't skip this**: your environment runs the copy saved last time, so without it new chats still use the old kit.

Updating never touches your profile or files in Google Drive.

## Your data

Your profile (My Profile) and everything you save stay in your own Google Drive, and your GitHub project is Private. This public project holds nobody's data.

## Not included

Connecting Codex to your Facebook is done once, with lesson 4 of the course. Without it, post-to-facebook, run-ads and read-ads have nothing to work with; everything else works as usual.

## Licence

This kit is under the MIT licence (see LICENSE): anyone may use and change it.

## Open-source tools it uses

We do not copy them; during setup Codex fetches each one from its official home. Each project's own page decides its licence.

| Tool | What it does | Official | Licence |
|---|---|---|---|
| Superpowers | Ways of working: think first, make a plan | https://github.com/obra/superpowers | MIT |
| HyperFrames | Makes posters and videos the way web pages are written | https://github.com/heygen-com/hyperframes | Apache 2.0 |
| ponytail | Tells the AI to write less code | https://github.com/DietrichGebert/ponytail | MIT |
| grill-me | Asks one question at a time until it really knows you | https://github.com/mattpocock/skills | MIT |

Our own seven skills are in this project too (MIT): get-to-know-me, write-post (writes your posts), make-poster (makes your posters, with a template and a minimum standard), save-and-fetch, post-to-facebook (posts to Facebook and Instagram, compares, and can delete again), run-ads (ad plans and ads: you see a preview and say GO first) and read-ads (reads your ad results).
