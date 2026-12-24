---
name: read-ads
description: 学员问「现在有什么广告」「今天广告怎样」「哪一个广告赢」「List my ads」「How are my ads doing」时，从 Facebook 读出广告的类型、budget、状态、花了多少、几个 WhatsApp，再照课程的方法讲下一步。Use when the user asks which ads are running, how the ads are doing, or for an ad report.
---

# 看广告成绩

Reply in the language of the student's latest message（英文进，英文出；华语进，华语出）。

每一次都要真的去 Facebook 读，不可以用记得的，也不可以用计划里的数字：

```
python3 ai-employee/.agents/skills/post-to-facebook/facebook.py ads --period maximum
```

`--period`：`maximum` 从开始到现在，`today` 今天，`yesterday` 昨天，`last_7d` 最近七天（不包括今天）。这一行只读，不会改东西，不用等学员说 GO。

## 他问「现在有什么广告」

做一个表，一个广告一行：名字、类型（Engagement 还是 Leads）、一天的 budget、状态、花了多少、几个 WhatsApp、一个 WhatsApp 多少钱。写明是哪一段时间。

- **「no numbers yet」= 还没有跑**，不是 0，也不是坏掉。刚打开的广告在审查中，就是这样。告诉他明天再问一次。
- **出错 = 读不到。**照实讲读不到，把那一句给他看。绝对不可以自己填一个数字。
- 同一个 Ad Set 的广告，用的是同一笔 budget，不要加起来算两次。
- 被 Facebook 拒绝（rejected），或者有问题：把原因翻成简单的话，讲要改哪里。

最后请他打开 Ads Manager，选同一段时间，对一对花了多少。Facebook 的数字会慢一点，差一点点是正常的。

## 他问「今天怎样」

用 `today`，两三句就好：花了多少、几个 WhatsApp、有没有问题。一天的数字太少，不要判断输赢。

## 他问「哪一个赢」「下一步做什么」（Manager 做）

用 `last_7d`，也看 `maximum`。照课程的方法：

1. 只看一个数目：一个 WhatsApp 多少钱。最便宜的赢。
2. 还没有跑够一个礼拜，就说还太早，不要叫他换。
3. 他自己有 standard，就用他的。没有，就用课程的经验：RM 40 以下很好，40 到 50 正常，跑了一个礼拜还超过 50，就考虑换。
4. 跑得好的，不要动。输的，关掉它，做一个新的加进同一个 Ad Set，跟赢的打。要关、要加，照 run-ads，等他说 GO。
5. 全部都贵：问题多半在 content，回去看讲给哪一种客户、第一句、海报。
6. WhatsApp 很多，可是没有人出来见面：问题在后面，来的人不对，或者 follow up 不够。约了几个、成交几个，Facebook 不知道，要问学员。

先讲结论，再讲数字，最后只给一个下一步。他说要存，就存进 `Ad Reports`（华语叫 广告报告），例如 `Ad report 2026-12-30`。
