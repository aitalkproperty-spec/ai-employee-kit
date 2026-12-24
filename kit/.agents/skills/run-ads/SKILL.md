---
name: run-ads
description: 学员要打 Facebook 广告时用：Manager 出广告计划，两个版本；Executive 照计划做好 preview，他说 GO 才上广告；关掉一个广告也用这一本。Use when the user asks for an ad plan, asks to build, run or launch Facebook ads, or to switch an ad on or off.
---

# 上广告

Reply in the language of the student's latest message（英文进，英文出；华语进，华语出）。

用 `ai-employee/.agents/skills/post-to-facebook/facebook.py`（下面用 `FB` 代表它），不要自己另外写 curl。

**一条规矩：打开广告，就开始花钱。学员看过 preview、知道一天花多少、说 GO，才上广告。**他一开始叫你上广告，不算 GO；「Do the work directly」「直接做」、之前 approve 计划，也不算。做完 preview 就停：给他看，问他，结束这次的回答，等他下一句。

## 第一步：计划（Manager 做）

照学员在课程学的方法：

- 一个广告，只讲给一种客户听。
- 类型用 Engagement：客户按了，直接 WhatsApp 他。
- 地区是规矩，一定要选对：产业在 Shah Alam，就选 Selangor 和 Kuala Lumpur。年龄只是参考，Facebook 会自己看着办。
- **做两个版本，让它们打架。**两个放在同一个 Ad Set，一起用同一笔钱，所以两个的地区、年龄、语言一定要一样。
- 至少跑一个礼拜，才判断。

先照 save-and-fetch 用 code 拿出 listing、贴文和海报。**直接用 code 搜索整个 Drive**（例如搜 `AW-001`），不要只列出文件夹：列出来是空的，不等于没有。搜了还是找不到，就问学员，不要自己重新做一张。一天放多少钱，一定要学员自己讲：他还没有讲，就问他一句。可以告诉他，课程里的经验是一个 WhatsApp 大约 RM 40 到 50，所以一天 RM 50，大约一天一个；这个是估计，不是保证。

**版本 A**：用已经存好的那一篇贴文和那一张海报，一个字都不改。
**版本 B**：讲给同一种客户，但是换一个开头、换一张海报。照 write-post 和 make-poster 做，资料只用 listing 里有的，签名一样。两张海报要一看就分得出，不要只换颜色。

计划写成一页，一行一样：

1. Listing 的 code 和名字
2. 讲给哪一种客户，为什么
3. 类型：Engagement，WhatsApp
4. 你调的 setting：地区、年龄（例如 25-65）、语言（全部、只英文，或者只华语）
5. 一天多少钱，**两个广告一起用**，跑一个礼拜大约多少。写明：Facebook 会另外加 service tax
6. 版本 A 和版本 B，每一个：贴文、海报、标题（海报下面那一行，短）、为什么这样讲
7. 客户按了以后，已经帮他打好的第一句（最多 80 个字母），和你的欢迎语
8. 几时看成绩、看什么：一个礼拜后，看哪一个的 WhatsApp 比较便宜

两张海报各放一张图进回答里：只放做好的海报，不要拼成一张小图，也不要放没有字的背景图。最后问他：「两个版本都可以吗？可以的话，回我一声，我就存起来。」他要改，就改了再给他看。

他说可以，就照 save-and-fetch 存好：计划放 `Ad Reports`（华语叫 广告报告），名字例如 `AW-001-WTS - Klang factory - logistics - ad plan`；版本 B 的贴文放 `Captions`，海报放 `Images & Videos`，名字后面加 `B`。然后告诉他：去 Executive 那边，说 `Build and run the two ads for AW-001 from the plan`。

## 第二步：做 preview，问 GO（Executive 做）

1. 从 Drive 拿出计划，和两个版本的贴文、海报。没有计划，请他先去 Manager 那边。两篇贴文存成 `caption-a.txt` 和 `caption-b.txt`，一字不改。
2. 两个版本各试做一次。广告还没有做，只会各做一张 preview，就是客户看到的样子（图的名字，程序会写出来）：

```
python3 FB ad --caption-file caption-a.txt --image poster-a.png --name "AW-001 - logistics - A" \
  --headline "标题" --daily-rm 50 --area "Selangor" --area "Kuala Lumpur" --age 25-65 --language all \
  --ready-message "第一句" --greeting "欢迎语"
```

3. 跟计划对一次：贴文、地区、年龄、语言、一天多少钱。不一样，就停下来告诉学员。
4. **给学员看**：两张 preview 的**图**直接放在回答里（`![preview](完整路径)`），不要只给路径。下面列出：地区、年龄、语言、一天多少钱（两个一起用），跑到他叫停为止，Facebook 另外加 service tax。最后问他：「没有问题，回我 GO，我就上广告。」英文：Reply GO and I'll run both ads.

## 第三步：他说 GO

1. 刚才那两行，各加 `--live --student-said "GO"`，引号里是他那一句的原话，不可以自己帮他填。没有给他看过，或者那一句不是 GO，程序不会做。这时两个广告做好了，还是关着的。记下两个广告号码。
2. 马上一起打开。数目写他刚才同意的那一个：

```
python3 FB on --ad 号码A --ad 号码B --total-daily-rm 50 --live --student-said "GO"
```

3. 数目跟他同意的不一样（例如以前的广告会一起醒来），程序不会打开：讲明是多少、有哪几个，再问一次 GO。
4. 告诉他：两个广告都上了，Facebook 现在写什么状态，Ads Manager 的 link，和 Facebook 自己的 preview link（程序有给的话）。刚打开通常是 In review，Facebook 检查好，才会开始跑、开始花钱。

只叫你做好、先不要打开的，就做到第 1 点为止。

## 关掉

他说要关哪一个，就先跑 `python3 FB off --ad 广告号码` 看名字对不对，对就加 `--live`。只关那一个，别的不动。赢的广告不要去改它的字和图。要加新的，就再做一个版本，名字往下排（C、D），放进同一个地区，跟赢的打。

## 卡住的时候

- **没有接 WhatsApp、没有银行卡、要填广告主（advertiser、payer）**：这三样只有学员自己可以做。把程序讲的步骤，用简单的话一步一步告诉他，做好了再跑同一行。不要叫他把卡号或密码给你。
- **广告主已经选好，Facebook 还是不收（Advertiser is missing）**：请他自己在 Ads Manager 用手做一个小广告：Create、Engagement、广告主和付款人选他验证过的名字、Publish，然后马上关掉那个广告。一步一步带他，一次讲一步。做好了，再跑同一行：程序会从那个广告读到广告主，以后每一个广告都不用再做。
- 要改一天的钱：请他自己在 Ads Manager 改那个 Ad Set 的 budget。
- 地区的名字 Facebook 没有：给他看有哪几个，让他选，不要猜。
- 钥匙（FACEBOOK_TOKEN）不可以写出来。出错就照实讲，不要说已经做好。
