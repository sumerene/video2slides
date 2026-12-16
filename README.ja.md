<p align="center">
  <img src="docs/images/video2slides.svg" width="252" alt="Video2Slides">
</p>

<p align="center">
  <a href="README.md">简体中文</a> · <a href="README.en.md">English</a> · <strong>日本語</strong> · <a href="README.es.md">Español</a>
</p>

<p align="center">
  <img src="docs/images/meeting.jpg" width="49%" alt="講演者とスライドが並ぶ元の映像">
  <img src="docs/images/handout.png" width="49%" alt="講演者と周囲の枠を除いた PDF のページ">
</p>

**Video2Slides** は、講演や授業の録画からスライドを抽出する AI エージェント用のスキルです。PDF の配布資料と、各スライドの画像を元の解像度で保存します。

**実測例**　[25 分間の録画](https://www.youtube.com/watch?v=_pLaV6SXmEs)から **33 ページ** の資料を **76 秒** で作成しました。画像の確認を含み、ダウンロード時間は除いています。DeepSeek のオフピーク料金で **約 0.05 中国元** です。

## インストールと使い方

**[スキルをダウンロード（ZIP）](https://github.com/sumerene/video2slides/archive/refs/heads/master.zip)** · [ミラー（第三者提供）](https://gh-proxy.com/https://github.com/sumerene/video2slides/archive/refs/heads/master.zip)

ダウンロードした ZIP と動画を同じフォルダーに入れます。AI エージェントでそのフォルダーを開き、次の文を送ってください。

```text
video2slides で動画からスライドを抽出してください。
未インストールの場合は、先に ZIP からインストールしてください。
講演者を画面から除き、内容が少しずつ加わるスライドは完成版だけを残してください。
画像を見て切り抜き範囲とページの抜けを確認し、イベントの紹介ページを除いてください。
最後に PDF と各スライドの画像の保存先を教えてください。
```

**豆包工作・WorkBuddy**　先に「スキル」から ZIP をインポートし、動画のフォルダーを開いて同じ文を送ります。

**動作条件**　ローカルファイルの読み書き、スクリプトの実行、画像の確認ができる AI エージェントが必要です。Python などが足りない場合は、インストールも依頼できます。

**検証結果**　同じ 1080p の録画を Codex と CodeBuddy CLI（DeepSeek）で別々に処理したところ、全 33 ページの内容と順序が一致しました。

## どのスライドを残す？

**内容が段階的に増える場合は完成版だけ。** この例では、5 つの工程を示す図が 6 段階で表示されます。途中の 5 枚は別に保存し、最後の 1 枚だけを PDF に入れます。途中の画像も必要なら「アニメーションの全段階を残して」と伝えてください。

| 旧版は工程 3 まで | 新版は全 5 工程 |
| :---: | :---: |
| ![最初の 3 工程だけが見える図](docs/images/build.jpg) | ![全 5 工程がそろった図](docs/images/complete.jpg) |

**図が同じでも、見出しが変われば両方残します。** 約 10 秒の間に、見出しが「各工程の違い」から「どの工程に専門知識が必要か」に変わっています。

| [21 分 11 秒](https://www.youtube.com/watch?v=_pLaV6SXmEs&t=1271s) · 変更前 | [21 分 21 秒](https://www.youtube.com/watch?v=_pLaV6SXmEs&t=1281s) · 変更後 |
| :---: | :---: |
| ![各工程の違いを示す見出し](docs/images/title-a.jpg) | ![専門知識が必要な工程を示す見出し](docs/images/title-b.jpg) |

## 速くて費用も抑えられる理由

**自動切り抜き**　動画の 11 か所でスライドの位置を調べ、プレビューに赤枠を表示します。通常は手動での確認は不要です。

**縮小画像で比較し、元の解像度で保存**　0.5 秒ごとに見出しと本文の変化を比較し、段階表示とページの切り替えを判別します。画面が安定してから保存します。

**AI による確認**　まず一覧を見て、判断が難しい画像だけを拡大します。今回 AI が見た画像は計 4 枚です。不要なページを除いた後は、保存済みの画像から PDF を作り直します。

スライドの位置が固定され、背景が明るく、文字が鮮明な動画に適しています。カメラが動く場合、切り替えが速い場合、数字が 1 桁しか変わらない場合は、元の動画と見比べてください。
