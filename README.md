# AI 员工装备包（Codex Cloud）

English: [README.en.md](README.en.md)

给做工业地产的 agent 用。装好以后，你的 Codex（在 Cloud 上，电脑关着也能用，手机就能下指令）会：

- 先认识你本人、你的生意和你喜欢的样子；
- 用「想清楚再做」的方法帮你想策略；
- 帮你写文案、做海报和短影片；
- 少写不必要的程序码，省你的体力（Usage）；
- 把定稿的东西原文存进你的 Google Drive，要用的时候才拿出来。

## 开始之前（全部用同一个 Google 户口）

建议先开一个专门做生意用的 Gmail，下面全部用它：连上 Google Drive 以后，AI 看得到整个 Drive。

1. ChatGPT：用 Google 注册，订阅 Plus。
2. ChatGPT → Plugins → 连 Google Drive（只开 Drive）。
3. GitHub：用 Google 注册免费户口。
4. ChatGPT 户口要开两步验证（连 GitHub 时它会叫你开）：手机装 Google Authenticator，扫电脑上的 QR code。

## 怎么装

1. 在 GitHub 开一个新的项目，名字就叫 `ai-employee`（后面固定的那段话会用到这个名字），一定选 **Private**，打开 Add README。
2. ChatGPT 设定 → Codex Cloud → Create environment → Connect GitHub → 在 GitHub 选 **Only select repositories**，只选这个项目 → 回到 ChatGPT 勾这个项目 → Get started。
3. 它会开一个设定对话。等它检查完，把下面这段话贴进去，按发送：

```
请打开 https://github.com/aitalkproperty-spec/ai-employee-kit ，读里面的 SETUP.md，照着帮我把 AI 员工装备包装进这个工作环境。每一步做之前，先用简单的中文告诉我你要做什么。
```

4. 装好后，按「Save and publish」。
5. 在这个工作环境开一个新的对话，模型选 GPT-6.2 Sol，把下面这段「来认识我」贴进去，按发送（只打「来认识我」四个字，它常常当成普通聊天）：

```
来认识我。请先读 ai-employee 项目里的 AGENTS.md，再照 ai-employee/.agents/skills/get-to-know-me/SKILL.md 来做：先准备好 Google Drive 的文件夹，然后一次问我一题。
```

## 每天怎么用

- 手机的 ChatGPT app → Codex → Cloud → 选你的工作环境。
- 两个对话：manager 选 GPT-6.2 Sol（要动脑的），executive 选 GPT-6.1 Terra（照做的）。每开一个新对话，先看一眼模型。
- 定稿了说「给我看，再存进 Google Drive 的 AI-Employee 文件夹」（只说「存起来」，它可能存到别的地方）；要用的时候说「拿出……」。东西都在 Google Drive 的 AI-Employee 里，手机直接看。
- 你用华语或英文跟它讲都可以，它用你的语言回答。

## 更新

1. ChatGPT 设定 → Codex Cloud → 你的工作环境右边的「⋯」→ **Continue setup**。
2. 它会开一个设定对话。等它准备好，贴这一段，按发送：

```
请打开 https://github.com/aitalkproperty-spec/ai-employee-kit ，读 UPDATE.md，帮我更新。
```

3. 更新完，按对话下面的「Save and publish」。**一定要按**：你的工作环境用的是上次存的版本，没按的话，新的对话还是用旧的。

你在 Google Drive 的资料和文件，更新时不会动。

## 你的资料

「我的资料」和你存的东西，都在你自己的 Google Drive；你的 GitHub 项目是 Private。这个公开项目里不放任何人的资料。

## 不包括

把 Codex 连上你的 Facebook 专页和广告户口，在之后的课程才教。

## 授权

这个装备包本身用 MIT 授权（见 LICENSE），谁都可以用、可以改。

## 用到的开源工具

我们不复制它们；装的时候，Codex 从它们官方的地方拿。授权以各项目官方页面为准。

| 工具 | 做什么 | 官方 | 授权 |
|---|---|---|---|
| Superpowers | 做事的方法：想清楚再做、做计划 | https://github.com/obra/superpowers | MIT |
| HyperFrames | 用网页的写法做海报和影片 | https://github.com/heygen-com/hyperframes | Apache 2.0 |
| ponytail | 叫 AI 少写程序码 | https://github.com/DietrichGebert/ponytail | MIT |
| grill-me | 一题一题问，直到真的了解你 | https://github.com/mattpocock/skills | MIT |
