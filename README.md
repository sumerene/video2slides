# Video2Slides

从固定机位的演讲录像中提取图片讲义。无需模型密钥、OCR 或独立显卡。将整个 video2slides 文件夹放入支持 SKILL.md 的技能目录，或直接在本目录执行下方命令。测试环境为 Windows、Python 3.14。

```sh
python -m pip install -r requirements.txt
python scripts/run.py "talk.mp4" --output "slides"
```

打开 slides/slides.pdf。默认先看 quick-001.jpg，每 40 个候选生成一张 quick-*.jpg，顶栏是程序绘制的裁剪预览。仅在有疑问时再看 layout.jpg、带时间的 review-*.jpg 或按 manifest.json 查原图。每次新建空输出目录，不清空已有文件。

脚本自动定位课件并在预览上画红框。AI Agent 复核裁剪和选页，通常无需用户手动画框或逐次确认。云端模型的文字调度和看图会消耗额度。无法看图时保留自动版，注明未做视觉复核。

**CodeBuddy CLI** 使用 `ViewImage` 查看图片，使用 `Read` 读取文字文件。非交互模式下，若设置了工具白名单，请同时允许这两个工具及必要的脚本命令。其他 AI Agent 可使用各自的看图工具。详见 [SKILL.md](SKILL.md)。

## 调整

| 需求 | 用法 |
|---|---|
| 只看裁剪位置 | 在命令后加 `--preview`，正式提取换新目录 |
| 全屏或指定区域 | `--roi 0 0 1 1` 或左、上、右、下的归一化坐标 |
| 保留逐步动画 | `--keep-builds` |
| 快速翻页 | `--interval 0.25 --stable 0.45`，会增加误收转场的可能 |
| 截取指定时段 | `--start 60 --end 480`，单位为秒 |
| 删除或恢复候选 | `python scripts/curate.py slides --exclude 1 2 --restore 8`，使用拼图编号，生成 final.pdf |
| 手动画框 | `python scripts/detect_roi.py --extract talk.mp4`，用红框标出 PPT 后运行 `python scripts/detect_roi.py annotated.png --test talk.mp4`，将结果传入 --roi |
| 回归测试 | `python scripts/test_slides.py` |

## 原理与边界

从 11 个时间点估计固定长边、常见画幅与白底覆盖率。找不到符合条件的区域就使用全屏。外框发生明显变化时跳过画面。顺序解码，默认对高帧率视频跳过部分非参考帧。在 640×360 副本上数明显变化的像素，保留稳定状态。浅底页面若主要增加深色内容、很少擦除旧内容且顶部稳定，就把早期步骤另存到 merged/。最后从原始尺寸彩色帧裁剪，使用 img2pdf 导出。

适合固定分屏、浅底、静态讲义。深色底、移动布局、实拍投影、持续视频或移动字幕需要人工核对。微小数字、短暂闪页可能漏掉。增量法无法理解语义，遮盖、重排或高亮仍可能多留几张。超长视频建议分段，候选缩略图会占用内存。

旧入口 extract_slides.py 调用新版，原双哈希和锐度阈值参数已移除。保留独立的 generate_pdf.py 和 upscale_slides.py，不默认放大。旧版见 [65b2a77](https://github.com/sumerene/video2slides/tree/65b2a77)。
