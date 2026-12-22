---
name: make-poster
description: 学员要做海报、广告图、Facebook 图片，或者要改一张做好的海报时用：照 example.jpg 的水准做工业地产海报，自己检查过才给他看。做短影片的画面也守同一套标准。Use when the user asks for a poster, an ad image or a Facebook picture for a property, or wants one changed.
---

# 做海报

先把这份读完，再开始画图。打开这个文件夹里的 `example.jpg` 看一眼。**这是最低的水准**：可以做得不一样，不可以比它差。学员没有讲要什么样子，就用 `template.html`，照着填，**颜色也照它的黑色和金色**：「我的资料」里喜欢的颜色，学员这一次讲「用我的颜色」才用。

用学员的语言跟他讲话（Reply in the language of the student's latest message）；海报上的字，跟贴文的语言。

## 先拿资料

1. 字：只用学员定好的贴文，或者他这一次给的资料。没有价钱、面积，就不写，也不留空格。不要编。
2. agent 的资料：「我的资料」（My Profile）里的签名，一个字都不改。
3. WhatsApp 号码：先看学员这一次的话，再看「我的资料」。
4. 人像：从 Google Drive 的 `图片和影片` / `Images & Videos` 拿「我的照片」（My photo）那个档案，下载来用。**人像只可以用学员自己的真照片：不可以用图片工具画、补、换衣服或者改脸。**对话里附上的图，常常看得到、拿不到档案；这样就停下来，请他把照片放进那个文件夹，叫「My photo」。
   号码或人像没有，就问他一次，两样一起问。他说不用，就不放人像，按钮写「WhatsApp me」。
5. 背景图：学员有那个产业的真实照片，就用真的。没有，才用图片工具画一张，直的 4:5，图里不要有字、logo、人。画的时候讲清楚：从转角看过去，看得到正面和侧面；建筑在图的正中间，屋顶大约在上面三分之一，下面三分之一是空的地面，上面是干净的天空；傍晚、灯亮着的最好看。

## 怎样做

1. 开一个临时文件夹，把 `template.html` 复制成 `index.html`，背景图放 `assets/background.png`，人像放 `assets/agent.jpg`（先裁到头和肩膀）。
2. 填好每一个 `{{ }}`。写着 OPTIONAL 的，不用就整块删掉。有价钱或面积用 A，没有用 B，只留一个。
3. 用 HyperFrames 出一张 PNG，1080 x 1350。在那个临时文件夹里跑这几行（Cloud 里自己家目录的缓存不能写，`npm_config_cache` 又会被拿掉，所以照抄）：

```
mkdir -p assets/fonts /tmp/hf
curl -fsSL 'https://raw.githubusercontent.com/google/fonts/main/ofl/montserrat/Montserrat%5Bwght%5D.ttf' -o assets/fonts/Montserrat.ttf
HYPERFRAMES_BROWSER_PATH=/usr/bin/chromium XDG_CACHE_HOME=/tmp/hf npx --yes --cache /tmp/hf/npm hyperframes snapshot . --at 0 --no-end -o out
```

4. 照下面的标准检查，有一样不对就改好再出，**然后才给学员看**。

## 最低标准

打开那张 PNG，看原来的大小一次，再缩到手机的大小（360 px 宽）看一次：

- 一张大照片铺满整张，上面压一层透明的深色。字很清楚，产业也看得清楚：屋顶在标题下面一点，大门不被字盖住。太低就把照片往上移，放大到刚好盖满就好；整栋建筑都要看得到，不要只剩一个角。
- 最大的字，是产业和地点，三秒内看得懂。标题最多两行。
- 有价钱或面积，就有一个很大的数字。
- 重点两到四个，每个一到三个字词，配一个意思对的小图标。同一样东西只讲一次，上面讲过的，下面不要再写。不要长句子，不要一段一段的字。
- 最下面一条明显的 bar：人像、名字、REN、agency 全名和注册号码、WhatsApp。
- 一种主色，加白色和深色。一种字体，两三种粗细；英文用样板的 Montserrat，不要换。
- 左右对齐同一条线。字不碰到边、不互相盖住、不压在人脸或产业最重要的地方。没有空空的一大块。
- AI 画的图，写上「示意图」（Illustrative image）。
- 每一个字都跟贴文和签名对过。人像跟「我的照片」是同一个人、同一张照片。

不要：白底加几段句子、一个大色块盖住照片、很多种颜色、爆炸贴纸、emoji、字上加很重的影子。

## 学员想要别的样子

照他讲的做，上面的标准不变。`--accent` 换成他的颜色就可以换色；bar 的颜色太深，bar 上的字就改成白色。也可以这样变：
- 安静高级：字更少，标题放中间，bar 变成一张白色的卡片。适合大块的地。
- 大字促销：深蓝色的上半部，黄色和白色的粗字，价钱放在一条红色上面。
- 白色卡片：照片在上面，下面一张白色卡片放资料。

华语海报：同一个版面，标题最多六个字一行。字体用 Noto Sans SC：`curl -fsSL 'https://raw.githubusercontent.com/google/fonts/main/ofl/notosanssc/NotoSansSC%5Bwght%5D.ttf' -o assets/fonts/NotoSansSC.ttf`，照样板里 Montserrat 那样加一段 `@font-face`，放在 font-family 的第二个；出图以后，看清楚每个字都有出来。

## 给学员看

海报和背景图照 save-and-fetch 存进 `图片和影片` / `Images & Videos`，再把海报直接给他看，问他有没有要改的。他要改，就只改他讲的地方，存成新的一版（v2、v3），旧的留着。

他后来才给价钱或面积：把 `template.html` 的 B 那一块换成 A，数字要大，「WhatsApp me for」就拿掉；不要把价钱小小地塞在标题下面。其他的都不动。
