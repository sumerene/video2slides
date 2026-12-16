<p align="center">
  <img src="docs/images/video2slides.svg" width="252" alt="Video2Slides">
</p>

<p align="center">
  <a href="README.md">简体中文</a> · <strong>English</strong> · <a href="README.ja.md">日本語</a> · <a href="README.es.md">Español</a>
</p>

<p align="center">
  <img src="docs/images/meeting.jpg" width="49%" alt="Original recording with the speaker and slides side by side">
  <img src="docs/images/handout.png" width="49%" alt="The same slide in the PDF, with the speaker and borders cropped out">
</p>

**Video2Slides** is an AI agent skill that extracts slides from recorded talks and classes. It saves a PDF handout and a full-resolution image of each slide.

**In one test**, a [25-minute 1080p recording](https://www.youtube.com/watch?v=_pLaV6SXmEs) yielded **33 slides** in **76 seconds**, including visual review but excluding download and image enhancement. Estimated cost at DeepSeek’s off-peak rates was **CNY 0.05**.

## Install and use

**[Download Skill (ZIP)](https://github.com/sumerene/video2slides/archive/refs/heads/master.zip)** · [Mirror (third-party)](https://gh-proxy.com/https://github.com/sumerene/video2slides/archive/refs/heads/master.zip)

Put the downloaded ZIP and your video in one folder. Open the folder in your AI agent and send this prompt.

```text
Use video2slides to extract slides from the video in this folder.
If needed, install the skill from the ZIP first.
Crop out the speaker. For slides that build up gradually, keep only the complete slide.
Review the images for cropping errors and missed slide changes. Remove the event intro.
Tell me where you saved the PDF and individual slide images.
```

**Doubao Work and WorkBuddy.** Import the ZIP under Skills first. Then open the video folder and send the same prompt.

**Requirements.** Your agent needs to read and write local files, run scripts, and view images. It can help install Python and any missing packages.

**Test results.** We processed the recording separately with Codex and CodeBuddy CLI (DeepSeek). Both produced identical 33-page handouts.

## Which slides make it into the PDF?

**When a slide builds up, keep the final version.** The speaker revealed this five-step workflow across six frames. Video2Slides saves the first five separately and puts the last one in the PDF. To include every stage, ask the agent to “keep all animation steps.”

| Previous version · Stopped at step 3 | Current version · All 5 steps |
| :---: | :---: |
| ![Workflow showing only the first three steps](docs/images/build.jpg) | ![Complete five-step workflow](docs/images/complete.jpg) |

**Same chart, new title? Keep both.** Just ten seconds apart, these slides make different points. The first highlights how the steps differ. The second explains which steps require subject expertise.

| [21:11](https://www.youtube.com/watch?v=_pLaV6SXmEs&t=1271s) · Original title | [21:21](https://www.youtube.com/watch?v=_pLaV6SXmEs&t=1281s) · New title |
| :---: | :---: |
| ![The first title highlights differences between steps](docs/images/title-a.jpg) | ![The second title explains which steps require expertise](docs/images/title-b.jpg) |

## What keeps it fast and inexpensive?

**Automatic cropping.** The script samples 11 points in the video to locate the slide boundaries. It outlines the crop in red on the preview. Manual confirmation is rarely needed.

**Small previews, full-resolution slides.** Every half second, the script compares thumbnails for changes in the title and body. It distinguishes gradual additions from slide changes and saves a full-resolution crop once the image settles.

**Clearer small text.** For crops narrower than 1920 pixels, the script doubles the image dimensions and sharpens the PDF pages. The original PNGs stay untouched. To skip enhancement, ask the agent to “use the original images for the PDF.”

**Selective visual review.** The agent checks an overview and opens individual images only when needed. It viewed just four images in this test. It then rebuilt the PDF from the saved slides.

Best results come from a fixed layout with clear text on a light background. Check the recording for missed slides if the camera moves, slides flash by, or only a single digit changes.
