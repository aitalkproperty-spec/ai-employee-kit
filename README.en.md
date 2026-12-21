# AI Employee Kit (Codex Cloud)

中文：[README.md](README.md)

For agents who sell and rent industrial property. Once it is set up, your Codex (in the Cloud, so it works with your computer off and takes orders from your phone) will:

- get to know you, your business and the look you like first;
- help you plan strategy the "think first, then act" way;
- write your captions and make posters and short videos;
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
3. It opens a setup chat. When it has finished checking, paste this paragraph and send it:

```
Please open https://github.com/aitalkproperty-spec/ai-employee-kit, read SETUP.md, and follow it to install the AI Employee Kit in this environment. Before each step, tell me in simple English what you are going to do.
```

4. When it is done, press "Save and publish".
5. Start a new chat in this environment, choose the model GPT-6.2 Sol, paste this "Get to know me" paragraph and send it (if you only type "Get to know me", it often treats it as small talk):

```
Get to know me. First read AGENTS.md in the ai-employee project, then follow ai-employee/.agents/skills/get-to-know-me/SKILL.md: set up the Google Drive folders first, then ask me one question at a time.
```

## Every day

- ChatGPT app on your phone → Codex → Cloud → choose your environment.
- Two chats: the manager on GPT-6.2 Sol (for thinking), the executive on GPT-6.1 Terra (for doing). Each time you open a new chat, check the model first.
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

Connecting Codex to your Facebook Page and ad account comes in a later lesson.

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
