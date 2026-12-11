# 昭黑 · Zhaohei Sans

给字幕用的黑体。四套地区字形、三档字重，静态 TTF，派生自 Noto Sans CJK。

![昭黑](specimen/hero.png)

## 一句话

屏幕上的一行字，停留不到两秒。昭黑把能省的空间都省给字本身：标点压半角、行距收紧、字重从 700 起步。

## 1.1 改了什么

**家族名统一。** 1.0 的家族名是 `Zhao Hei SC`（两个词），1.1 改成 `Zhaohei Sans SC`，跟仓库名、检索串对齐。装过旧版的，先在系统里删掉旧家族，再装新的，否则字体列表里会出现两份。

**加了 gasp 表。** 全域强制灰度抗锯齿，小字号不被切成黑白两档。

**没动的。** 字重仍是 400 / 700 / 900，标点仍是半角，度量仍是 880 / -240。

## 屏幕档

- 480p：用 700 或 900，字号不低于 20px，黑边 2px。400 在 480p 发虚。
- 720p：三档都站得住，400 不低于 24px，700 / 900 不低于 20px。

## 改了什么

**标点。** 十一类中文标点从全角 1000 压到 500 em，引号贴向文字，逗号句号按字面位置放。同一句 16 字，源字体排出来 704px，昭黑 594px，少 15.6%。这不是审美选择，是行宽换算出来的字数。

![标点对照](specimen/punctuation.png)

**字重。** 只有 400 / 700 / 900。字幕默认 700：1080p 下 CRF 30 的 H.265 压完，700 的笔画还立得住，400 开始发软。900 留给运动镜头和大特写。400 不是配字幕用的，是给干净素材、大字号和 UI 用的。

**度量。** typo 880 / -240，打开 USE_TYPO_METRICS，三个平台读同一套行高。

**字形。** 四套：简中、繁中、日文、韩文，各自独立文件。繁中版的「骨」换成简体轮廓（连同 gvar 数据一起搬），这是唯一一处刻意的跨区统一。

![字形对照](specimen/orthography.png)

## 下载

Releases 按字形分四包：`zhaohei-sc`、`zhaohei-tc`、`zhaohei-jp`、`zhaohei-kr`。每包三档字重，附 OFL。资产里也挂了单文件，只要一档可以直接下。

## 字符覆盖

| 文件 | 基本区汉字 | 扩展 A | 谚文 | 假名 | 拉丁 | 西里尔 | 总码位 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SC | 20,976 | 6,582 | — | 189 | 191 | 66 | 30,890 |
| TC | 15,383 | 575 | — | 189 | 191 | 66 | 20,745 |
| JP | 12,747 | 203 | — | 189 | 191 | 66 | 16,732 |
| KR | 8,138 | 93 | 11,172 | 189 | 191 | 66 | 23,174 |

四份文件互不通用。简中版里排韩文会掉字，反之亦然。要一个文件通吃，得回到 Pan 方案，那会撞 65,535 字形上限。

## 安装

Windows 双击安装，macOS 拖进字体册，Linux：

```bash
cp ZhaoHei-*.ttf ~/.local/share/fonts/ && fc-cache -f
```

播放器不用额外设置。libass、VSFilter、ffmpeg 直接读 hmtx，标点半角是烘进字宽的，不依赖 palt/halt——很多播放器根本不启用那些特性。

## 字号

1080p：30–44px，700 档，3px 黑边。720p：22–30px。低于 20px 换界面字体更合适。

## 编码

同一句字幕，加胶片颗粒后按 x265 CRF 30 编码再解码，700 与 900 的笔画完整，400 的边缘明显变软。AV1（libaom CRF 40，约 0.94 Mbps）解码后锐度更高——决定字形能否看清的是码率与字号，不是解码器。

![编码测试](specimen/codec.png)

## 构建

```bash
pip install fonttools
python build/build_zh.py SC   # SC / TC / JP / KR
```

源文件是 Noto Sans CJK 可变字体，脚本实例化到 400 / 700 / 900，然后烘标点、改度量、改名。TC 版先把「骨」从 SC 搬过来。

## 许可

SIL Open Font License 1.1。上游为 Noto Sans CJK（Adobe + Google），保留名 `Source` 与商标 `Noto` 均未使用。改动清单在 `NOTICE.md`。衍生作品仍是 OFL：可商用、可再分发、可嵌入软件与视频，不可单独售卖字体文件。

---

## English

**Zhaohei Sans** is a sans for subtitles and on-screen text. Four regional orthographies (SC, TC, JP, KR), three static weights, derived from Noto Sans CJK.

A line of subtitle stays on screen for under two seconds. Everything that can yield space yields it to the glyphs: punctuation cut to half an em, line gap tightened, weights starting at 700.

Eleven classes of CJK punctuation go from a full em to half an em; quotes sit against the text they enclose. A 16-character line that measures 704px upstream measures 594px here at 44px — 15.6% tighter.

Weights are 400 / 700 / 900 only. Subtitles should use 700: at 1080p with H.265 at CRF 30, 700 survives and 400 softens. 900 is for motion and close-ups; 400 is for clean plates, large sizes and UI.

Vertical metrics are unified to typo 880/−240 with `USE_TYPO_METRICS` set, so Windows, macOS and Android read the same line height.

The four files are not interchangeable. SC carries 20,976 Hanzi of the basic block and no Hangul; KR carries 8,138 Hanzi and 11,172 Hangul syllables. A single file covering all four scripts would hit the 65,535 glyph limit.

Licensed under SIL OFL 1.1. Upstream is Noto Sans CJK; the reserved name `Source` and the `Noto` trademark are not used. `NOTICE.md` lists every modification.
��可商用、可再分发、可嵌入软件与视频，不可单独售卖字体文件。

---

## English

**Zhaohei Sans** is a sans for subtitles and on-screen text. Four regional orthographies (SC, TC, JP, KR), three static weights, derived from Noto Sans CJK.

A line of subtitle stays on screen for under two seconds. Everything that can yield space yields it to the glyphs: punctuation cut to half an em, line gap tightened, weights starting at 700.

Thirty classes of CJK punctuation go from a full em to half an em — the eleven marks (、。，：；！？「『《」』》) plus brackets, quotes and book-title marks. A line that measures 560px upstream measures 440px here at 40px — 21% tighter, three more characters per line.

The SC release is rebuilt from the full Noto Sans CJK SC master: 44,810 codepoints, 2,108 Extension-B characters, 65,535 glyphs. The `halt` / `palt` features are removed, because the half-width advance is already baked into `hmtx`; leaving them in would squeeze punctuation to zero when a renderer enables them.

Weights are 400 / 700 / 900 only. Subtitles should use 700: at 1080p with H.265 at CRF 30, 700 survives and 400 softens. 900 is for motion and close-ups; 400 is for clean plates, large sizes and UI.

Vertical metrics are unified to typo 880/−240 with `USE_TYPO_METRICS` set, so Windows, macOS and Android read the same line height.

The four files are not interchangeable: SC carries 20,976 Hanzi of the basic block and 11,172 Hangul syllables, TC and JP carry no Hangul. A single file covering all four scripts would hit the 65,535 glyph limit.

Licensed under SIL OFL 1.1. Upstream is Noto Sans CJK; the reserved name `Source` and the `Noto` trademark are not used. `NOTICE.md` lists every modification.
