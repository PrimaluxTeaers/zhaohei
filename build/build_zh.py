#!/usr/bin/env python3
"""Build Zhaohei Sans static weights from the Noto Sans CJK variable fonts.

Usage:
    python build/build_zh.py SC      # SC | TC | JP | KR
    python build/build_zh.py all

Source files (not in this repo, download from googlefonts/noto-cjk releases):
    src/NotoSansSC-VF.ttf, src/NotoSansTC-VF.ttf, src/NotoSansJP-VF.ttf, src/NotoSansKR-VF.ttf

What the script does, in order:
    1. TC only: replace U+9AA8 (骨) outline + gvar data with the SC version.
    2. Set eleven classes of CJK punctuation to a 500/1000 advance, shifting
       the outline so quotes hug their text.
    3. Instantiate wght 400 / 700 / 900 (native master values, no interpolation).
    4. Set vertical metrics (typo 880 / -240, gap 0), USE_TYPO_METRICS.
    5. Rename, drop variable tables, save.
"""
import os
import sys

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

PUNCT_W = 500
TRACKED = 11

SRC = {
    "SC": ("src/NotoSansSC-VF.ttf", "Zhaohei Sans SC", "昭黑 SC"),
    "TC": ("src/NotoSansTC-VF.ttf", "Zhaohei Sans TC", "昭黑 TC"),
    "JP": ("src/NotoSansJP-VF.ttf", "Zhaohei Sans JP", "昭黑 JP"),
    "KR": ("src/NotoSansKR-VF.ttf", "Zhaohei Sans KR", "昭黑 KR"),
}
WEIGHTS = [(400, "Regular"), (700, "Bold"), (900, "Black")]


def unify_bone(target, sc):
    """Copy the SC glyph and its gvar deltas over the TC 骨."""
    name = "uni9AA8"
    if name not in sc.getGlyphOrder():
        return
    target["glyf"][name] = sc["glyf"][name]
    target["hmtx"][name] = sc["hmtx"][name]
    if "gvar" in target and "gvar" in sc:
        for table in (target["gvar"],):
            if name in table.variations:
                table.variations[name] = sc["gvar"].variations[name]


def half_punct(font, width=PUNCT_W):
    """Cut full-width CJK punctuation to `width`, shifting the outline."""
    upem = font["head"].unitsPerEm
    assert upem == 1000, f"expected 1000 upem, got {upem}"
    hmtx = font["hmtx"]
    glyf = font["glyf"]
    cmap = font.getBestCmap()
    tight_right = {"uni300C", "uni300E", "uni3008", "uni300A", "uni3010", "uniFF08"}
    tight_left = {"uni300D", "uni300F", "uni3009", "uni300B", "uni3011", "uniFF09"}
    centered = {"uni3001", "uni3002", "uniFF0C", "uniFF1A", "uniFF1B", "uniFF1F", "uniFF01"}
    for code in (0x3001, 0x3002, 0xFF0C, 0xFF1A, 0xFF1B, 0xFF1F, 0xFF01,
                 0x300C, 0x300D, 0x300E, 0x300F, 0x3008, 0x3009, 0x300A, 0x300B,
                 0x3010, 0x3011, 0xFF08, 0xFF09):
        gname = cmap.get(code)
        if not gname:
            continue
        old_adv, lsb = hmtx[gname]
        shift = 0
        if gname in tight_right:
            shift = old_adv - width
        elif gname in centered or gname in tight_left:
            shift = (old_adv - width) // 2
        if shift and gname in glyf:
            g = glyf[gname]
            if hasattr(g, "coordinates") and g.coordinates is not None:
                for i in range(len(g.coordinates)):
                    x, y = g.coordinates[i]
                    g.coordinates[i] = (x - shift, y)
        hmtx[gname] = (width, lsb - shift)


def set_metrics(font, upm=1000, asc=880, desc=-240, gap=0):
    hhea = font["hhea"]
    os2 = font["OS/2"]
    hhea.ascent, hhea.descent, hhea.lineGap = asc, desc, gap
    os2.sTypoAscender, os2.sTypoDescender, os2.sTypoLineGap = asc, desc, gap
    os2.usWinAscent, os2.usWinDescent = asc, -desc
    os2.version = 4
    os2.fsSelection = (os2.fsSelection | (1 << 7))
    os2.achVendID = "NONE"


NOTICE = {
    "SC": ("Copyright 2014-2021 Adobe (http://www.adobe.com/), with Reserved Font Name "
           "'Source'; copyright Google Inc. Derivative of Noto Sans CJK SC, renamed to "
           "Zhaohei Sans SC, modified (punctuation width, vertical metrics). Distributed "
           "under SIL OFL 1.1. The reserved name 'Source' and the trademark 'Noto' are not used."),
    "TC": ("Copyright 2014-2021 Adobe (http://www.adobe.com/), with Reserved Font Name "
           "'Source'; copyright Google Inc. Derivative of Noto Sans CJK TC, renamed to "
           "Zhaohei Sans TC, modified (punctuation width, vertical metrics, U+9AA8 replaced "
           "with the SC outline). Distributed under SIL OFL 1.1. The reserved name 'Source' "
           "and the trademark 'Noto' are not used."),
    "JP": ("Copyright 2014-2021 Adobe (http://www.adobe.com/), with Reserved Font Name "
           "'Source'; copyright Google Inc. Derivative of Noto Sans CJK JP, renamed to "
           "Zhaohei Sans JP, modified (punctuation width, vertical metrics). Distributed "
           "under SIL OFL 1.1. The reserved name 'Source' and the trademark 'Noto' are not used."),
    "KR": ("Copyright 2014-2021 Adobe (http://www.adobe.com/), with Reserved Font Name "
           "'Source'; copyright Google Inc. Derivative of Noto Sans CJK KR, renamed to "
           "Zhaohei Sans KR, modified (punctuation width, vertical metrics). Distributed "
           "under SIL OFL 1.1. The reserved name 'Source' and the trademark 'Noto' are not used."),
}

LICENSE = ("This Font Software is licensed under the SIL Open Font License, Version 1.1. "
           "This Font Software is distributed on an \"AS IS\" BASIS, WITHOUT WARRANTIES OR "
           "CONDITIONS OF ANY KIND, either express or implied. Derivative work; distributed "
           "under OFL 1.1 only.")


def build(script, weight, style):
    path, family, cn = SRC[script]
    font = TTFont(path)
    if script == "TC":
        unify_bone(font, TTFont(SRC["SC"][0]))
    half_punct(font)
    font = instantiateVariableFont(font, {"wght": float(weight)})
    set_metrics(font)
    ps = f"ZhaoHei{script}-{style}"
    for nid, val in ((1, family), (2, style), (3, f"{family};{style};v1.000"),
                     (4, f"{family} {style}"), (6, ps), (16, family), (17, style)):
        font["name"].setName(val, nid, 3, 1, 0x409)
        if nid in (1, 4, 16):
            font["name"].setName(cn if nid != 4 else f"{cn} {style}", nid, 3, 1, 0x804)
    font["name"].setName(NOTICE[script], 0, 3, 1, 0x409)
    font["name"].setName(LICENSE, 13, 3, 1, 0x409)
    font["name"].setName("https://openfontlicense.org", 14, 3, 1, 0x409)
    font["name"].setName(ps, 8, 3, 1, 0x409)
    font["OS/2"].usWeightClass = weight
    font["head"].macStyle = 1 if style == "Bold" else 0
    sel = font["OS/2"].fsSelection & ~0x41
    font["OS/2"].fsSelection = sel | (0x20 if style == "Bold" else 0x40)
    font["head"].fontRevision = 1.0
    for tag in ("fvar", "gvar", "avar", "HVAR", "MVAR", "STAT", "cvar"):
        if tag in font:
            del font[tag]
    out = f"fonts/ZhaoHei-{script}-{style}.ttf"
    os.makedirs("fonts", exist_ok=True)
    font.save(out)
    print(f"{out}  {os.path.getsize(out):,} B")


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "all"
    scripts = list(SRC) if target == "all" else [target]
    for sc in scripts:
        for weight, style in WEIGHTS:
            build(sc, weight, style)
