# Video2Slides · 把视频里的 PPT 变成 PDF 讲义

Video2Slides 是一个 **AI 技能（Skill）**，可以导入豆包工作、WorkBuddy 等 AI Agent。给它一段会议录像或网课，说一句「帮我把 PPT 整理成 PDF」，就能拿到一份按播放顺序排好的讲义和每页的 PNG 原图。

**[下载 Skill 压缩包](https://github.com/sumerene/video2slides/archive/refs/heads/master.zip)**　·　[国内备用下载（第三方加速）](https://gh-proxy.com/https://github.com/sumerene/video2slides/archive/refs/heads/master.zip)　·　[安装和使用](#安装和使用)　·　[看动画怎么处理](#怎么判断该留哪一页)

| 会议录像 · 左边是讲者，右边是 PPT | 导出的讲义 · 自动裁掉讲者和会场边框 |
| :---: | :---: |
| <img src="docs/images/meeting.jpg" alt="原视频中讲者和幻灯片同框" width="650"> | <img src="docs/images/handout.png" alt="同一时刻的讲义，只保留标题、正文、图表和页脚" width="650"> |

上图取自 [ADIA Lab 会议录像的 10 分 23 秒](https://www.youtube.com/watch?v=_pLaV6SXmEs&t=623s)。点图可放大。输出为**图片版 PDF**，适合阅读和批注，不含可编辑的 PPT 源文件。

## 25 分钟的录像，整理出 33 页讲义

用上面这段 1080p 录像测试，新版先提取 **34 页**，AI Agent 看图后去掉 **1 页活动介绍**，留下 **33 页讲义**。整个过程无需手动画框、确认裁剪或逐页挑图。

| 关心什么 | 这次实测的结果 |
| --- | --- |
| 准确度 | 核对页码和动画后，**本例未发现漏页**。[旧版](https://github.com/sumerene/video2slides/tree/65b2a77) 在相同裁剪范围下只截到 7 页完整讲义。 |
| 速度 | **约 76 秒**。本地提取约 46 秒，AI 看图复核和重排约 30 秒。计时到最终 PDF 生成，不含下载。 |
| 费用 | 按 **DeepSeek 低谷价估算约 0.05 元**。本地脚本扫描视频，AI 只看了 1 张总览和 3 张原图。 |

<details>
<summary>谁跑的测试？换一个 AI，结果还一样吗？</summary>

课件从封面到第 38 页，其中第 16 至 21 页是同一张图的 6 个动画画面。合并后应有 33 页。按每秒抽一帧的画面交叉核对，本例未发现其他漏页。

Codex 和 CodeBuddy CLI 中的 DeepSeek V4.1 Flash（High）分别处理了[同一段录像](https://www.youtube.com/watch?v=_pLaV6SXmEs)，使用[同一版脚本](https://github.com/sumerene/video2slides/tree/6010c84)。没有预先告诉 DeepSeek 该留几页。两份 PDF 的 33 页顺序相同，逐页渲染后像素一致。

时间和费用取自 DeepSeek 成功复现的那一次。共调用模型 8 次，按 2026 年 12 月 16 日凌晨的[空闲时段价格](https://api-docs.deepseek.com/zh-cn/quick_start/pricing/)和当次用量估算，未计入前期调试。豆包工作和 WorkBuddy 按各自的规则消耗额度。实际速度和费用会随电脑、视频和模型变化。

</details>

## 安装和使用

### 1. 下载技能包

在电脑上点 **[下载 Video2Slides](https://github.com/sumerene/video2slides/archive/refs/heads/master.zip)**，保存 `video2slides-master.zip`，先不用解压。下载慢可用上方的备用链接。

下面两款客户端任选一个。按各自的技能导入指引操作即可。上面的完整实测使用了 Codex 和 CodeBuddy CLI。

### 2. 选一个你在用的客户端安装

**[豆包工作电脑版](https://www.doubao.com/work)**

1. 打开左侧的「技能 · 连接器 · 伙伴」，进入「技能」。
2. 选择「导入本地技能文件」，选中刚下载的 ZIP。若窗口要求选择文件夹，解压后选择能直接看到 `SKILL.md` 和 `scripts` 的那一层。
3. 新建对话，在「更多技能」里找 `video2slides`。[查看豆包工作介绍](https://www.feishu.cn/content/article/7677519271848610746)

**[WorkBuddy 电脑版](https://www.workbuddy.cn/)**

1. 点左侧「专家 · 技能 · 连接器」→「技能」→「添加技能」→「上传技能」。
2. 选择刚下载的 ZIP，按提示完成安全检查。
3. 在「已安装」里找到 `video2slides`，确认开关已打开，再新建对话。[查看官方图文教程](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)

### 3. 给它视频，复制这句话

第一次建议用电脑里的高清 MP4。把它单独放进一个文件夹，在客户端里打开这个文件夹。复制下面这段话发送。

```text
请用 video2slides 从当前文件夹的 MP4 里提取 PPT，整理成 PDF。
自动裁掉讲者，逐条出现的动画只留完整的一页。
请看图检查裁剪和翻页情况，去掉活动介绍页。
完成后给我 PDF 和每页原图的保存位置。
```

首次使用可能需要安装 Python 和几个处理视频的工具，可以直接让 AI 帮你安装。提取需要客户端能读写文件、运行本地脚本，复核还需要 AI 能看图。遇到权限提示，请核对操作范围后再确认。

**手里只有链接？** 也可以把这句和你有权下载的 B 站或 YouTube 视频链接一起发给 AI。下载需要能访问视频，并安装 yt-dlp。

```text
请用 video2slides 提取这个视频的 PPT，优先使用最高画质，整理成 PDF。
```

**完成后打开哪个文件？** 优先打开 `final.pdf`。如果无需删页或恢复页面，成品就是 `slides.pdf`。同一文件夹里的 `slide_*.png` 是单页图片，可能包括复核时去掉的页面。

<details>
<summary>装好了却没跑起来？</summary>

- **AI 说找不到技能**　检查技能已启用，再开一个新对话。只上传 `SKILL.md` 会缺少脚本，请重新导入整个技能包。
- **AI 找不到视频**　把 MP4 文件拖进对话框，或复制文件的完整路径发给 AI，确认客户端有权限打开它。
- **提示缺少 Python 或模块**　把报错发回对话，补一句「请检查 Python 环境，根据这个技能的 requirements.txt 安装缺少的依赖，然后继续」。
- **视频链接打不开**　改用已保存到电脑的高清视频。
- **显示“未做视觉复核”**　当前 AI 没能看到图片。打开输出目录中的 `quick-001.jpg`，看上方红框有没有切掉课件、下面有没有混入无关画面。长视频可能有多张总览。

</details>

## 怎么判断该留哪一页

**同一张图分 6 次讲完，PDF 里只留最后 1 张。** 下面这页逐步增加方框和箭头。新版把前面的步骤另存，最后一张进讲义。想看每一步，可以告诉 AI「保留所有动画步骤」。

| 旧版停在第 3 步 | 新版保留完整的 5 步 |
| :---: | :---: |
| ![流程图只出现了前三步](docs/images/build.jpg) | ![流程图的五个步骤全部出现](docs/images/complete.jpg) |

**图表很像，标题换了，两张都留。** 下面两页只隔了约 10 秒。第一张强调各步骤的差异，第二张解释哪些步骤需要专业知识。只看图表，很容易漏掉这一页。

| [21 分 11 秒](https://www.youtube.com/watch?v=_pLaV6SXmEs&t=1271s) · 原标题 | [21 分 21 秒](https://www.youtube.com/watch?v=_pLaV6SXmEs&t=1281s) · 新标题 |
| :---: | :---: |
| ![第一张标题介绍工作流程](docs/images/title-a.jpg) | ![第二张标题解释不同步骤的知识要求](docs/images/title-b.jpg) |

## 为什么快，也省模型费用？

1. **脚本找位置。** 从视频里选 11 个时间点，找反复出现的 PPT 边界，在预览上自动画红框。成品里没有红框。
2. **小图找变化，原图做讲义。** 默认每半秒比较一次缩略图，等画面稳定后再保存。检查标题和正文的变化，区分逐步补全和翻页。
3. **AI 集中复核。** 把裁剪预览和候选页拼成总览。AI 先看总览，有疑问才打开原图。删页时用已有截图重新生成 PDF，无需重扫视频。

最适合 **PPT 位置固定、浅色背景、文字清楚** 的录像。镜头移动、频繁换布局、快速闪页或只改一个数字时，建议对照原视频检查。可告诉 AI「按时间分段处理」或「提高采样频率」。

> **处理内部会议时请注意**，使用云端 AI 复核会将课件截图发送给模型服务商。需要完全离线时，使用下方的本地脚本并自行检查，避免把资料发给云端。

<details>
<summary>其他 AI Agent、离线运行和高级选项</summary>

支持本地脚本的 AI Agent 可将解压后的文件夹改名为 `video2slides`，放入客户端的技能目录。确保 `SKILL.md`、`requirements.txt` 和 `scripts/` 在同一层。CodeBuddy CLI 请用 `ViewImage` 看图，`Read` 读取文字。非交互运行时，记得允许这两个工具和所需脚本命令。详见 [SKILL.md](SKILL.md)。

已安装 Python 和依赖后，本地视频可离线处理，无需模型密钥或独立显卡。在解压后的技能目录打开终端，替换视频路径，每次使用新的输出目录。

```sh
python -m pip install -r requirements.txt
python scripts/run.py "talk.mp4" --output "slides"
```

测试环境为 Windows、Python 3.14。打开 `slides/slides.pdf`。每 40 个候选生成一张 `quick-*.jpg`，编号对应 `manifest.json`，与 PDF 页码可能不同。需要核对细节时查看 `layout.jpg` 和 `review-*.jpg`。

| 需求 | 命令或追加参数 |
| --- | --- |
| 只预览裁剪 | `--preview`，正式提取换新目录 |
| 全屏或指定区域 | `--roi 0 0 1 1`，依次为左、上、右、下的相对位置，范围 0 到 1 |
| 保留动画过程 | `--keep-builds` |
| 快速翻页 | `--interval 0.25 --stable 0.45`，可能多收转场 |
| 只截取第 1 至 8 分钟 | `--start 60 --end 480` |
| 删除和恢复候选 | `python scripts/curate.py slides --exclude 1 2 --restore 8`，生成 `final.pdf` |
| 手动标注区域 | `python scripts/detect_roi.py --extract talk.mp4`，画红框后运行 `python scripts/detect_roi.py annotated.png --test talk.mp4`，把结果传给 `--roi` |
| 运行测试 | `python scripts/test_slides.py` |

旧入口 `extract_slides.py` 也调用新版，原双哈希和锐度阈值参数已移除。仍可单独使用 `generate_pdf.py` 和 `upscale_slides.py`。

</details>
