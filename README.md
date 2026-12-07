# 昭黑 · Zhaohei Sans

给字幕用的黑体。四套地区字形、三档字重，静态 TTF，派生自 Noto Sans CJK。

![昭黑](specimen/hero.png)

## 一句话

屏幕上的一行字，停留不到两秒。昭黑把能省的空间都省给字本身：标点压半角、行距收紧、字重从 700 起步。

## 名字

昭是明亮，黑是黑体。合起来就是“黑底上的亮字”——字幕原本的样子。英文名走拼音 `Zhaohei Sans`，图的是检索唯一；双关只在汉字里成立，`Bright on black` 是给读不懂汉字的人的一句解释，不是翻译。

## 改了什么

**标点。** 十一类中文标点从全角 1000 压到 500 em，引号贴向文字，逗号句号按字面位置放。同一句 16 字，源字体排出来 704px，昭黑 594px，少 15.6%。这不是审美选择，是行宽换算出来的字数。

![标点对照](specimen/punctuation.png)

**字重。** 只有 400 / 700 / 900。字幕默认 700：1080p 下 CRF 30 的 H.265 压完，700 的笔画还立得住，400 开始发软。900 留给运动镜头和大特写。400 不是配字幕用的，是给干净素材、大字号和 UI 用的。

**度量。** typo 880 / -240，打开 USE_TYPO_METRICS，三个平台读同一套行高。

**字形。** 四套：简中、繁中、日文、韩文，各自独立文件。繁中版的「骨」换成简体轮廓（连同 gvar 数据一起搬），这是唯一一处刻意的跨区统一。

![字形对照](specimen/orthography.png)

## 下载

Releases 里 TC / JP / KR 各一包（`zhaohei-tc.zip`、`zhaohei-jp.zip`、`zhaohei-kr.zip`），简中三档以单文件挂在资产里，只要一档可以直接下。每包三档字重，附 OFL。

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

**Name.** 昭 (zhāo) is bright, 黑 (hēi) is black, as in 黑体, the sans category. Together: bright on black — exactly what a subtitle is. The Latin form is pinyin, picked so the string is unique; the pun only exists in Chinese, and *Bright on black* states it for readers who cannot read the characters.

A line of subtitle stays on screen for under two seconds. Everything that can yield space yields it to the glyphs: punctuation cut to half an em, line gap tightened, weights starting at 700.

Eleven classes of CJK punctuation go from a full em to half an em; quotes sit against the text they enclose. A 16-character line that measures 704px upstream measures 594px here at 44px — 15.6% tighter.

Weights are 400 / 700 / 900 only. Subtitles should use 700: at 1080p with H.265 at CRF 30, 700 survives and 400 softens. 900 is for motion and close-ups; 400 is for clean plates, large sizes and UI.

Vertical metrics are unified to typo 880/−240 with `USE_TYPO_METRICS` set, so Windows, macOS and Android read the same line height.

The four files are not interchangeable. SC carries 20,976 Hanzi of the basic block and no Hangul; KR carries 8,138 Hanzi and 11,172 Hangul syllables. A single file covering all four scripts would hit the 65,535 glyph limit.

Licensed under SIL OFL 1.1. Upstream is Noto Sans CJK; the reserved name `Source` and the `Noto` trademark are not used. `NOTICE.md` lists every modification.
