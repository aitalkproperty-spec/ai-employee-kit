---
name: post-to-facebook
description: 学员说「帮我 post」「post AW-001」「Post AW-001 to my Facebook and Instagram」时，把 Google Drive 里定稿的贴文和海报 post 上他的 Facebook Page 和 Instagram；学员要核对 post 出去的跟定稿一样不一样，或者要删掉刚才的 post，也用这一本。Use when the user asks to post a saved caption and poster to Facebook or Instagram, to check that a post is the same as the saved version, or to delete a post.
---

# Post 上 Facebook 和 Instagram

Reply in the language of the student's latest message（英文进，英文出；华语进，华语出）。

全部用这个文件夹里的 `facebook.py`，不要自己另外写 curl。对话的位置在项目的上一层，所以路径是 `ai-employee/.agents/skills/post-to-facebook/facebook.py`，下面用 `FB` 代表它。

**一条规矩：post 出去，全世界都看得到。一定先给学员看，他看了这一版、说 GO，才加 `--live`。**他一开始叫你 post，不算 GO；「Do the work directly」「直接做」、选第几个版本（例如回 1），也不算。试做完就停：给他看，问他，结束这次的回答，等他下一句。字或图改了，要再给他看，再等一次 GO。

## 怎样做

1. **拿定稿。**照 save-and-fetch，用 listing 的 code 搜索整个 Drive（例如搜 `AW-001`），拿出贴文和海报，拿最新的。只列出文件夹是空的，不等于没有。同一个 listing 有几份（英文、华语，或者讲给不同客户），问他一句要 post 哪一份。没有定稿，就先照 write-post 和 make-poster 做，不要自己临时写。
2. **放进临时文件夹。**贴文一字不改，存成 `caption.txt`（UTF-8）；海报就用原来的 PNG，程序会自己变成 JPEG。
3. **试做。**这一步什么都不会 post，只会做一张 `preview.png`，就是 post 出来的样子：

```
python3 FB post --caption-file caption.txt --image poster.png
```

4. **给学员看 preview**：把 `preview.png` 的**图**直接放在回答里（`![preview](完整路径)`），不要只给路径。下面写：post 去哪一个 Page、哪一个 Instagram，还有整篇贴文（preview 里只看得到前面几行，跟真的一样）。字或图改了，就再试做一次，给他看新的 preview。最后写：「看过没有问题，回我 GO，我就 post。」英文：Reply GO and I'll post it.
5. **他说 GO**，同一行后面加 `--live --student-said "GO"`，引号里是他那一句的原话，一字不改。没有给他看过，或者那一句不是 GO，程序不会 post。不可以自己帮他填 GO。
6. 把两条 link 给他，然后马上核对。

同一篇贴文，程序不会 post 两次。所以中间断了，或者 Instagram 不成功，就照样再跑同一行，它只补还没有做到的。

## 核对

```
python3 FB compare --caption-file caption.txt --image poster.png
```

它从 Facebook 和 Instagram 把 post 读回来，跟定稿一个字一个字比。告诉学员：两边是「一样」，还是哪一行不一样（两行都写出来）。`caption.txt` 一定要是 Drive 里的定稿，不可以用你记得的字。

然后请他自己打开两条 link，用手机看三样：价钱和面积、WhatsApp 号码、海报有没有被切掉。

**有不对的：**你把对的那一篇放在一个方便复制的框里，请他自己在手机改：打开那个 post，按「⋯」，Edit。海报错了，就照下面删掉，再 post 过。

## 删掉一个 post

删了就拿不回来，所以一定再问一次。

1. 先跑这一行，什么都不会删，只会写出要删的是哪两条 link：

```
python3 FB delete --caption-file caption.txt
```

2. 告诉学员：要删的是哪一篇（第一句）、Facebook 和 Instagram 的 link，写明删了拿不回来。问他：「确定要删，回我 GO。」英文：Reply GO and I'll delete it. 他一开始叫你删，不算 GO。
3. 他说 GO，才加 `--live --student-said "GO"`（他的原话）。只删这一篇，别的 post 不碰。
4. 告诉他两边删了没有。Instagram 不给删（NOT deleted），就照程序写的步骤，请他自己在手机删，不要说已经删了。

## 记得

- 钥匙（FACEBOOK_TOKEN）不可以写出来，也不可以放进文件。
- listing code 不写进贴文。
- 出错，就把程序讲的那一句用简单的话告诉学员，不要说已经 post 了。它讲得出要怎样做，就照做；同样的错两次，就停下来问他。
- 有几个 Page，程序会问是哪一个：问学员，然后加 `--page "名字"`。
