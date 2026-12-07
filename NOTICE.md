# NOTICE

上游字体：**Noto Sans CJK**（可变字体，SIL OFL 1.1）

版权声明（保留原文）：

> Copyright 2014-2021 Adobe (http://www.adobe.com/), with Reserved Font Name 'Source'.
> Copyright Google Inc.

保留名 `Source` 与商标 `Noto` 均未用于本衍生字体。本字体家族名为 **Zhaohei Sans / 昭黑**。

## 修改清单

1. **实例化**：从可变字体取 wght 400 / 700 / 900 三个原生母版值，输出静态 TTF（不做插值，轮廓与上游母版一致）。
2. **标点宽度**：十一类中文标点（、。，：；！？「」『』《》）的 advance 由 1000 改为 500，并按字面位置水平平移轮廓——前引号贴右、后引号贴左、居中式标点左移半格、简体字面偏左者不动。
3. **垂直度量**：`hhea` 与 `OS/2` 的 typo 值统一为 880 / -240 / 0；`OS/2` 升到 version 4，`fsSelection` 置 bit 7（USE_TYPO_METRICS）。
4. **字形替换（仅 TC）**：U+9AA8「骨」的 `glyf` 轮廓与 `gvar` 变体数据由 SC 版替换，使繁体版与简体版该字同形。
5. **改名**：家族名 `Zhaohei Sans` / 中文名 `昭黑`；PostScript 名为 `ZhaoHeiSC-Regular`、`ZhaoHeiSC-Bold`、`ZhaoHeiSC-Black`（TC/JP/KR 同理）；上游 name 表记录全部清除后重写。
6. **移除可变表**：`fvar`、`gvar`、`avar`、`HVAR`、`MVAR`、`STAT` 均不保留。

没有改动字形轮廓本身（除上述「骨」与标点平移外），没有增删字符。

## 上游许可

SIL Open Font License 1.1，全文见 `OFL.txt`。本衍生字体同样以 OFL 1.1 发布。
