---
name: make-poster
description: 学员要做海报、广告图、Facebook 图片，或者要改一张做好的海报时用：照 example.jpg 的水准做工业地产海报，自己检查过才给他看。做短影片的画面也守同一套标准。Use when the user asks for a poster, an ad image or a Facebook picture for a property, or wants one changed.
---

# 做海报

先把这份读完，再开始画图。打开这个文件夹里的 `example.jpg` 看一眼。**这是最低的水准**：可以做得不一样，不可以比它差。学员没有讲要什么样子，就用 `template.html`，照着填，**颜色也照它的黑色和金色**：「我的资料」里喜欢的颜色，学员这一次讲「用我的颜色」才用。

用学员的语言跟他讲话（Reply in the language of the student's latest message）；海报上的字，跟贴文的语言。

## 先拿资料

1. 字：只用学员定好的贴文，或者他这一次给的资料。没有价钱、面积，就不写，也不留空格。不要编。listing code 不写上去。
2. agent 的资料：先看学员附上的名片（照片也可以）：名字、REN 号码、agency 的全名和注册号码、手机号码（就是 WhatsApp）。名片上看不清楚的，才看「我的资料」（My Profile）里的签名。两边不一样，或者哪里都没有号码，就问他一次。email 和地址不用放上海报。名片只要发一次：他说可以存的时候，「我的资料」里还没有 WhatsApp 号码，就一起加上去，告诉他一声。
3. **不放人像。**学员自己开口要放，才放，而且只可以用他自己的真照片：不可以用图片工具画、补、换衣服或者改脸。
4. 背景图：学员有那个产业的真实照片，就用真的。没有，才用图片工具画一张，直的 4:5，图里不要有字、logo、人。画的时候讲清楚：从转角看过去，看得到正面和侧面；建筑在图的正中间，屋顶大约在上面三分之一，下面三分之一是空的地面，上面是干净的天空；傍晚、灯亮着的最好看。

## 怎样做

1. 开一个临时文件夹，把 `template.html` 复制成 `index.html`，背景图放 `assets/background.png`。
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
- 重点两到四个，先放学员选好的那一种客户最在意的，每个一到三个字词，配一个意思对的小图标。同一样东西只讲一次，上面讲过的，下面不要再写。不要长句子，不要一段一段的字。
- 最下面一条明显的 bar：名字、REN、agency 全名和注册号码、WhatsApp。
- 一种主色，加白色和深色。一种字体，两三种粗细；英文用样板的 Montserrat，不要换。
- 左右对齐同一条线。字不碰到边、不互相盖住、不压在产业最重要的地方。没有空空的一大块。
- 海报上只放上面讲的字，不另外加「示意图」这类小字，贴文里也不加。背景图是 AI 画的，就在对话里跟学员讲一句：有真实照片，可以发给你换上去。
- 每一个字都跟贴文和名片对过，号码一个一个数字对。

不要：白底加几段句子、一个大色块盖住照片、很多种颜色、爆炸贴纸、emoji、字上加很重的影子。

## 学员想要别的样子

照他讲的做，上面的标准不变。`--accent` 换成他的颜色就可以换色；bar 的颜色太深，bar 上的字就改成白色。也可以这样变：
- 安静高级：字更少，标题放中间，bar 变成一张白色的卡片。适合大块的地。
- 大字促销：深蓝色的上半部，黄色和白色的粗字，价钱放在一条红色上面。
- 白色卡片：照片在上面，下面一张白色卡片放资料。

华语海报：同一个版面，标题最多六个字一行。字体用 Noto Sans SC：`curl -fsSL 'https://raw.githubusercontent.com/google/fonts/main/ofl/notosanssc/NotoSansSC%5Bwght%5D.ttf' -o assets/fonts/NotoSansSC.ttf`，照样板里 Montserrat 那样加一段 `@font-face`，放在 font-family 的第二个；出图以后，看清楚每个字都有出来。

## 给学员看

把海报的**图**直接放在回答里（`![poster](PNG 的完整路径)`），不要只给一个 link；贴文放上面，海报放下面。贴文写了华语和英文两份，海报也各做一张。然后问他有没有要改的。他要改，就只改他讲的地方，做成新的一版（v2、v3），旧的留着。

他说可以了，你自己照 save-and-fetch 把海报和背景图存进 `图片和影片` / `Images & Videos`。**不要叫学员自己去 Google Drive 放东西、搬东西。**

他后来才给价钱或面积：把 `template.html` 的 B 那一块换成 A，数字要大，「WhatsApp me for」就拿掉；不要把价钱小小地塞在标题下面。其他的都不动。
