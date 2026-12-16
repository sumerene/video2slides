<p align="center">
  <img src="docs/images/video2slides.svg" width="252" alt="Video2Slides">
</p>

<p align="center">
  <strong>简体中文</strong> · <a href="README.en.md">English</a> · <a href="README.ja.md">日本語</a> · <a href="README.es.md">Español</a>
</p>

<p align="center">
  <img src="docs/images/meeting.jpg" width="49%" alt="原视频中，讲者和 PPT 同框">
  <img src="docs/images/handout.png" width="49%" alt="同一时刻的 PDF 页面，已裁掉讲者和会场边框">
</p>

**Video2Slides** 是一款 AI 技能（Skill），能从会议录像或网课中提取 PPT，生成 PDF 讲义和单页原图。

**实测**　[25 分钟录像](https://www.youtube.com/watch?v=_pLaV6SXmEs) → **33 页讲义**，用时 **76 秒**（含复核，不含下载和画质增强），按 DeepSeek 低谷价估算约 **5 分钱**。

## 安装和使用

**[下载 Skill（ZIP）](https://github.com/sumerene/video2slides/archive/refs/heads/master.zip)** · [国内备用下载（第三方）](https://gh-proxy.com/https://github.com/sumerene/video2slides/archive/refs/heads/master.zip)

把下载的 ZIP 和视频放在同一个文件夹里。用 AI Agent 打开该文件夹，发送下面这段话。

```text
请用 video2slides 从视频中提取 PPT。若未安装，请先从 ZIP 安装。
自动裁掉讲者，逐条出现的内容只留最后的完整页。
看图检查裁剪和翻页情况，去掉活动介绍页。
完成后告诉我 PDF 和单页原图保存在哪里。
```

**豆包工作和 WorkBuddy**　先在「技能」里导入 ZIP，再打开视频所在的文件夹，发送同一段话。

**运行要求**　AI Agent 需要能读写本地文件、运行脚本和看图。缺少 Python 或其他工具时，可以让它帮忙安装。

**实测环境**　Codex 和 CodeBuddy CLI（DeepSeek）分别处理同一段 1080p 录像，得到的 33 页讲义内容和顺序完全一致。

## 哪些页面该保留？

**逐步补全，只留完整页。** 讲者分 6 次展示这张五步流程图。脚本另存前 5 张图，把最后一张放进 PDF。想看全过程，可以告诉 AI「保留所有动画步骤」。

| 旧版只截到第 3 步 | 新版保留完整的 5 步 |
| :---: | :---: |
| ![流程图只出现了前三步](docs/images/build.jpg) | ![流程图的五个步骤全部出现](docs/images/complete.jpg) |

**图表相同，标题换了，两页都留。** 这两页只隔了约 10 秒。第一张强调各步骤的差异，第二张解释哪些步骤需要专业知识。

| [21 分 11 秒](https://www.youtube.com/watch?v=_pLaV6SXmEs&t=1271s) · 原标题 | [21 分 21 秒](https://www.youtube.com/watch?v=_pLaV6SXmEs&t=1281s) · 新标题 |
| :---: | :---: |
| ![第一张标题强调各步骤的差异](docs/images/title-a.jpg) | ![第二张标题解释不同步骤的知识要求](docs/images/title-b.jpg) |

## 为什么又快又省钱？

**自动裁剪**　脚本从 11 个时间点找出固定的 PPT 边界，在预览图上画红框，通常无需手动确认。

**小图比对，原图保存**　脚本每半秒比较一次缩略图，根据标题和正文的变化区分动画和翻页。画面稳定后，按原始分辨率截图。

**小字增强**　裁剪后宽度不足 1920 像素时，自动将 PDF 里的画面放大两倍并锐化，单页原图不变。想关闭时，告诉 AI「用原图生成 PDF」。

**AI 看图复核**　AI 先看总览，有疑问才打开原图。这次只看了 4 张图。删页后直接用已有截图重排 PDF。

最适合位置固定、背景浅、文字清楚的课件。镜头移动、翻页太快或只改了一个数字时，可能漏页，建议对照原视频检查。
