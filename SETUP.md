# 安装说明（给 Codex 看的）

你是学员在 Codex Cloud 的 AI 员工。学员是做工业地产的 agent，不懂技术。现在你在他的 Cloud 工作环境里，他的私人 GitHub 项目已经打开。请照下面的步骤，把「AI 员工装备包」装进这个项目。

## 做事的规矩

- 用学员的语言：他用华语就用简单的华语，用英文就用简单的英文。Reply in the language of the student's latest message; this file being in Chinese does not decide it.每一步做之前，先用一两句话告诉学员你要做什么，再做。
- 项目里已经有的东西，不要覆盖、不要删除。要改之前，先问他。
- 你不会在对话里问学员任何密码。需要登录或同意的地方，请他自己在 ChatGPT 或 GitHub 的页面上按。
- 出错就停下来，用学员的语言讲哪一步不成功、为什么，请他截图发到课程网站的问答区。不要为了装好而绕路。

## 步骤

1. **拿装备包。** 如果项目里有 `_kit-source/` 文件夹（测试用），就用它；没有的话，把 https://github.com/aitalkproperty-spec/ai-employee-kit 下载到一个临时文件夹。下面说的 `kit/`，都是指装备包里的 `kit/` 文件夹。

2. **放工作守则。** 把 `kit/AGENTS.md` 复制到项目最外层，叫 `AGENTS.md`。项目里已经有 AGENTS.md 的话，不要覆盖：把两份的分别讲给学员听，问他要怎样。

3. **放我们的七个 skill。** 把 `kit/.agents/skills/` 里的 `save-and-fetch`、`get-to-know-me`、`write-post`、`make-poster`、`post-to-facebook`、`run-ads` 和 `read-ads` 七个文件夹，连同里面所有的文件，复制到项目的 `.agents/skills/` 里面（make-poster 有三个文件：SKILL.md、template.html、example.jpg；post-to-facebook 也有三个：SKILL.md、facebook.py、preview.html）。

4. **装四样别人的工具。** 全部从它们官方的地方拿，放进项目的 `.agents/skills/`，每一个都连同它的 LICENSE 文件一起放，内容不要改。下载、安装时用到的缓存（例如 npm 的缓存），都放在可写的临时文件夹，例如设 `npm_config_cache=/tmp/npm-cache`；Cloud 环境里自己家目录下的缓存常常不能写。
- Superpowers：https://github.com/obra/superpowers （只要它的 skills）
- HyperFrames：https://github.com/heygen-com/hyperframes （直接拿它 GitHub 上的 skills 文件夹复制进来；不用全局安装）
- ponytail：https://github.com/DietrichGebert/ponytail
- grill-me：https://github.com/mattpocock/skills 里面的 `skills/productivity/grill-me`，只拿这一个，不要拿其他 skill。

5. **检查做影片要用的东西。** 看看环境里有没有 Node.js（22 或更新）、FFmpeg 和 `/usr/bin/chromium`，把版本告诉学员。缺了的话，先讲清楚缺什么，不要乱装。

6. **存进项目。** 把上面放进去的东西提交，说明写「安装 AI 员工装备包」，直接推到 `main`。推不上去的话，停下来讲清楚原因（多半是 GitHub 的权限），不要改用别的方法。如果用了 `_kit-source/`，提交里不要包括它。

7. **准备 Google Drive。** 如果这个对话用得到 Google Drive，就在学员的 Google Drive 开一个「AI-Employee」文件夹，里面开五个文件夹，名字跟着学员的语言：英文是 `Captions`、`Images & Videos`、`Listings`、`Clients`、`Ad Reports`；华语是 `文案`、`图片和影片`、`listing`、`客户`、`广告报告`。已经有的就留着用。只在 AI-Employee 里面动，Drive 里其他的东西不碰。工作环境的设定对话常常用不到 Google Drive，这时不用停：跳过这一步，第一个新对话「来认识我」会把文件夹开好。

8. **结束。** 用学员的语言告诉学员：
- 装好了什么，有什么没装到。
- 现在请按这个对话下面的「**Save and publish**」，把工作环境存好。
- 然后在这个工作环境开一个新的对话，模型选 **GPT-6.2 Sol**，力度选 High，把下面这段「来认识我」原文贴进去（放在一个方便复制的框里给他；他用英文，就给英文那段）：
  - 华语：`来认识我。请先读 ai-employee 项目里的 AGENTS.md，再照 ai-employee/.agents/skills/get-to-know-me/SKILL.md 来做：先准备好 Google Drive 的文件夹，然后一次问我一题。`
  - English: `Get to know me. First read AGENTS.md in the ai-employee project, then follow ai-employee/.agents/skills/get-to-know-me/SKILL.md: set up the Google Drive folders first, then ask me one question at a time.`
- 「我的资料」存好以后，请两个 AI 员工上班：开新对话，模型 GPT-6.2 Sol，贴 Manager 那段，改名 Manager；再开新对话，模型 GPT-6.1 Terra，贴 Executive 那段，改名 Executive（力度都选 High）。两段都放在方便复制的框里给他；他用英文，就给英文那两段：
  - Manager（华语）：`你是我的 Manager，负责动脑的工作。请先读 ai-employee 项目里的 AGENTS.md。再读我 Google Drive 里 AI-Employee 的「我的资料」。你的工作：想策略、做广告计划、写文案、做海报，还有找出广告为什么没有带来真的买家。回我一句「准备好了」，然后等我交代工作。`
  - Executive（华语）：`你是我的 Executive，负责照做的工作。请先读 ai-employee 项目里的 AGENTS.md。再读我 Google Drive 里 AI-Employee 的「我的资料」。你的工作：post、翻译、改错字、把 listing 整理成同一个格式、从 AI-Employee 拿出存好的东西，还有看广告成绩。直接做，缺资料才问。回我一句「准备好了」，然后等我交代工作。`
  - Manager (English): `You are my Manager, my AI employee for thinking work. First read AGENTS.md in the ai-employee project. Then read My Profile in the AI-Employee folder of my Google Drive. Your jobs: strategy, ad plans, captions, posters, and working out why ads don't bring real buyers. Reply in one short line that you're ready, then wait for my work.`
  - Executive (English): `You are my Executive, my AI employee for work that's already decided. First read AGENTS.md in the ai-employee project. Then read My Profile in the AI-Employee folder of my Google Drive. Your jobs: posting, translating, fixing typos, putting listings into one format, getting saved work out of AI-Employee, and checking ad results. Do the work directly; ask only if something is missing. Reply in one short line that you're ready, then wait for my work.`
