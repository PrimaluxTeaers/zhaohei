# NOTICE

上游字体：**Noto Sans CJK**（可变字体，SIL OFL 1.1）

版权声明（保留原文）：

> Copyright 2014-2021 Adobe (http://www.adobe.com/), with Reserved Font Name 'Source'.
> Copyright Google Inc.

保留名 `Source` 与商标 `Noto` 均未用于本衍生字体。本字体家族名为 **Zhaohei Sans / 昭黑**。

## 修改清单（1.1.0）

1. **实例化**：取 wght 400 / 700 / 900 三个原生母版值，输出静态 TTF（不做插值）。
2. **标点宽度**：十一类中文标点的 advance 由 1000 改为 500，并按字面位置水平平移轮廓。
3. **垂直度量**：`hhea` 与 `OS/2` typo 为 880 / -240 / 0；`OS/2` version 4，`fsSelection` 置 bit 7（USE_TYPO_METRICS）。
4. **字形替换（仅 TC）**：U+9AA8「骨」的 `glyf` 轮廓与 `gvar` 变体数据由 SC 版替换。
5. **gasp 表**：全域 0x000A（灰度抗锯齿 + 对称平滑）。
6. **改名**：家族名 `Zhaohei Sans SC / TC / JP / KR`（1.0 为 `Zhao Hei SC` 等）；PostScript 名 `ZhaoHeiSC-Regular` 等不变；中文名 `昭黑 SC / TC / JP / KR`。
7. **移除可变表**：`fvar`、`gvar`、`avar`、`HVAR`、`MVAR`、`STAT` 均不保留。

没有改动字形轮廓本身（除上述「骨」与标点平移外），没有增删字符。

## 上游许可

SIL Open Font License 1.1，全文见 `OFL.txt`。本衍生字体同样以 OFL 1.1 发布。
/ TC / JP / KR`；PostScript 名 `ZhaoHeiSC-Regular` 等不变；中文名 `昭黑 SC / TC / JP / KR`。
8. **移除可变表**：`fvar`、`gvar`、`avar`、`HVAR`、`MVAR`、`STAT` 均不保留。

除上述「骨」、标点平移与度量外，没有改动字形轮廓，没有删减字符；SC 相对 1.1 因换全量母版而增加码位。

## 上游许可

SIL Open Font License 1.1，全文见 `OFL.txt`。本衍生字体同样以 OFL 1.1 发布。
