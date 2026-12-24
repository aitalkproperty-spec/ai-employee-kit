# 更新说明（给 Codex 看的）

学员说「帮我更新」或「Update my kit」时，照下面做。用学员的语言（华语或英文）；每一步做之前，先告诉学员你要做什么。

1. **先拿 GitHub 上最新的项目。** 在项目里跑 `git pull origin main`。工作环境用的是上次 Save and publish 时存的版本，不先拿，会少了之后的改动。
2. **拿最新的装备包。** 把 https://github.com/aitalkproperty-spec/ai-employee-kit 下载到一个临时文件夹。
3. **换我们自己的东西。** 用新的 `kit/.agents/skills/` 里的 `save-and-fetch`、`get-to-know-me`、`write-post`、`make-poster`、`post-to-facebook`、`run-ads` 和 `read-ads` 七个文件夹（连同里面所有的文件），换掉项目 `.agents/skills/` 里的旧版本；以前没有的，就放进去。
4. **工作守则。** 把新的 `kit/AGENTS.md` 跟项目的 `AGENTS.md` 比一比。有不一样的地方，讲给学员听，问他要不要换。学员自己改过的地方，不要盖掉。
5. **更新四样工具。** Superpowers（https://github.com/obra/superpowers）、HyperFrames（https://github.com/heygen-com/hyperframes）、ponytail（https://github.com/DietrichGebert/ponytail）、grill-me（https://github.com/mattpocock/skills 的 skills/productivity/grill-me），从官方的地方拿最新版，换掉项目里的旧版本，连同 LICENSE。缓存照 SETUP.md 第 4 步，放在可写的临时文件夹。
6. **存进项目。** 提交，说明写「更新 AI 员工装备包」，直接推到 `main`。
7. **学员的东西一律不动。** Google Drive 里的「我的资料」（或 My Profile），还有 AI-Employee 里所有的文件，不要改、不要删、不要搬。
8. **结束。** 告诉学员更新了什么，请他按这个对话下面的「Save and publish」。没按的话，新的对话还是用旧版本。

出错的时候，照 SETUP.md 里「做事的规矩」做。
