# AI 员工装备包（Codex Cloud）

English: [README.en.md](README.en.md)

给做工业地产的 agent 用。装好以后，你的 Codex（在 Cloud 上，电脑关着也能用，手机就能下指令）会：

- 先认识你本人、你的生意和你喜欢的样子；
- 用「想清楚再做」的方法帮你想策略；
- 你从 WhatsApp copy 一段产业资料，paste 给它，它就写好文案、做好海报；也可以做短影片；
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
3. 它会开一个设定对话，自己先检查一遍（这一次用的是 Astra）。等它检查完，按下面的模型按钮，改成 GPT-6.2 Sol，力度拉到写着 High，再把下面这段话贴进去，按发送：

```
请打开 https://github.com/aitalkproperty-spec/ai-employee-kit ，读里面的 SETUP.md，照着帮我把 AI 员工装备包装进这个工作环境。每一步做之前，先用简单的中文告诉我你要做什么。
```

   如果它说下载出错，先回它一句「请再试一次下载」；还是不行，才截图发到课程网站的问答区。

4. 装好后，按「Save and publish」。
5. 让它可以上网查地点（写贴文之前，它会先看那一区适合什么客户）：ChatGPT 设定 → Codex Cloud → ai-employee 旁边的三点 → Edit → 往下拉，Additional allowed domains 旁边的笔 → 把下面整个名单贴进去 → Save → 出来再按一次 Save。这些都是公开的网站；不在名单上的，它打不开。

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

6. 在这个工作环境开一个新的对话，模型选 GPT-6.2 Sol，旁边的力度选 High，把下面这段「来认识我」贴进去，按发送（只打「来认识我」四个字，它常常当成普通聊天）：

```
来认识我。请先读 ai-employee 项目里的 AGENTS.md，再照 ai-employee/.agents/skills/get-to-know-me/SKILL.md 来做：先准备好 Google Drive 的文件夹，然后一次问我一题。
```

## 请两个 AI 员工上班：Manager 和 Executive

「我的资料」存好以后，开两个对话，以后一直用这两个。

1. 开新对话 → 选你的工作环境 → 模型 GPT-6.2 Sol，力度 High → 贴下面这段 → 它回「准备好了」。在左边这个对话旁边按「⋯」→ Rename，改名 **Manager**。

```
你是我的 Manager，负责动脑的工作。请先读 ai-employee 项目里的 AGENTS.md。再读我 Google Drive 里 AI-Employee 的「我的资料」。你的工作：想策略、做广告计划、写文案、做海报，还有找出广告为什么没有带来真的买家。回我一句「准备好了」，然后等我交代工作。
```

2. 再开一个新对话 → 选你的工作环境 → 模型 GPT-6.1 Terra，力度 High → 贴下面这段 → 一样按「⋯」→ Rename，改名 **Executive**。

```
你是我的 Executive，负责照做的工作。请先读 ai-employee 项目里的 AGENTS.md。再读我 Google Drive 里 AI-Employee 的「我的资料」。你的工作：post、翻译、改错字、把 listing 整理成同一个格式、从 AI-Employee 拿出存好的东西，还有看广告成绩。直接做，缺资料才问。回我一句「准备好了」，然后等我交代工作。
```

## 每天怎么用

- 手机：ChatGPT app → Codex → 在对话列表打开 **Manager** 或 **Executive**。
- 在左边找 **Manager** 或 **Executive**，直接交代工作：要动脑的找 Manager，已经想好、叫它照做的找 Executive。
- 要另开新的 Manager 或 Executive 对话（例如旧的太长了），先看一眼模型和力度，再贴回上面那一段。只是临时问一件事的新对话，也先贴这一句，再交代工作（不贴的话，它常常不照装备包的规矩做）：

  ```
  请先读 ai-employee 项目里的 AGENTS.md。
  ```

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

把 Codex 连上你的 Facebook，要照课程第四课做一次。没有连，post-to-facebook、run-ads、read-ads 这三个用不到，其他的照常。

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

我们自己写的七个 skill 也在这里（MIT）：get-to-know-me（来认识我）、write-post（写贴文）、make-poster（做海报，有样板和最低标准）、save-and-fetch（存起来、拿出来）、post-to-facebook（post 上 Facebook 和 Instagram，核对，也可以删掉）、run-ads（广告计划和上广告，先给你看 preview，你说 GO 才上）、read-ads（看广告成绩）。
