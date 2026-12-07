#!/usr/bin/env python3
"""昭黑 v1.1 静态三字重：从 Noto Sans CJK 可变源实例化为 400/700/900，四个地区版。
新增 gasp 表，小字号强制灰度抗锯齿。"""
import sys, copy
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
import build_vf as B
from fontTools.ttLib import newTable

PUNCT_W = 500

SRC = {
    'SC': ('vf/NotoSansSC-VF.ttf', 'Zhaohei Sans SC', '昭黑 SC'),
    'TC': ('vf/NotoSansTC-VF.ttf', 'Zhaohei Sans TC', '昭黑 TC'),
    'JP': ('vf/NotoSansJP-VF.ttf', 'Zhaohei Sans JP', '昭黑 JP'),
    'KR': ('vf/NotoSansKR-VF.ttf', 'Zhaohei Sans KR', '昭黑 KR'),
}
WGHTS = [(400, 'Regular'), (700, 'Bold'), (900, 'Black')]

NOTICE = {
    'SC': "Copyright 2014-2021 Adobe (http://www.adobe.com/), with Reserved Font Name 'Source'; copyright Google Inc. Derivative of Noto Sans CJK SC, renamed to Zhaohei Sans SC, modified (punctuation width, vertical metrics), distributed under SIL OFL 1.1. The reserved names 'Source' and 'Noto' are not used.",
    'TC': "Copyright 2014-2021 Adobe (http://www.adobe.com/), with Reserved Font Name 'Source'; copyright Google Inc. Derivative of Noto Sans CJK TC, renamed to Zhaohei Sans TC, modified (punctuation width, vertical metrics, one CJK glyph replaced for glyph-shape unification), distributed under SIL OFL 1.1. The reserved names 'Source' and 'Noto' are not used.",
    'JP': "Copyright 2014-2021 Adobe (http://www.adobe.com/), with Reserved Font Name 'Source'; copyright Google Inc. Derivative of Noto Sans CJK JP, renamed to Zhaohei Sans JP, modified (punctuation width, vertical metrics), distributed under SIL OFL 1.1. The reserved names 'Source' and 'Noto' are not used.",
    'KR': "Copyright 2014-2021 Adobe (http://www.adobe.com/), with Reserved Font Name 'Source'; copyright Google Inc. Derivative of Noto Sans CJK KR, renamed to Zhaohei Sans KR, modified (punctuation width, vertical metrics), distributed under SIL OFL 1.1. The reserved names 'Source' and 'Noto' are not used.",
}

LIC = ("This Font Software is licensed under the SIL Open Font License, Version 1.1. "
       "This Font Software is distributed on an \"AS IS\" BASIS, WITHOUT WARRANTIES OR "
       "CONDITIONS OF ANY KIND, either express or implied. Derivative work; "
       "distributed under OFL 1.1 only.")


def add_gasp(f):
    g = newTable('gasp')
    g.version = 1
    g.gaspRange = {0xFFFF: 0x000A}
    f['gasp'] = g


def build(script, wght, style):
    path, fam, cn = SRC[script]
    f = TTFont(path)
    if script == 'TC':
        B.unify_bone(f, TTFont(SRC['SC'][0]))
    B.bake_punct(f, PUNCT_W)
    inst = instantiateVariableFont(f, {'wght': float(wght)})
    B.set_metrics(inst, gap=0)
    ps = f'ZhaoHei{script}-{style}'
    import os
    os.makedirs('fonts', exist_ok=True)
    out = f'fonts/ZhaoHei-{script}-{style}.ttf'
    for nid, val in ((1, fam), (3, f'{fam};{style};v1.000'), (4, f'{fam} {style}'),
                     (6, ps), (16, fam), (17, style), (2, style)):
        inst['name'].setName(val, nid, 3, 1, 0x409)
        if nid in (1, 4, 16):
            inst['name'].setName(cn if nid != 4 else f'{cn} {style}', nid, 3, 1, 0x804)
    inst['name'].setName(NOTICE[script], 0, 3, 1, 0x409)
    inst['name'].setName(LIC, 13, 3, 1, 0x409)
    inst['name'].setName('https://openfontlicense.org', 14, 3, 1, 0x409)
    inst['name'].setName(ps, 8, 3, 1, 0x409)
    inst['OS/2'].usWeightClass = wght
    inst['head'].macStyle = 1 if style == 'Bold' else 0
    sel = inst['OS/2'].fsSelection & ~0x41
    inst['OS/2'].fsSelection = sel | (0x20 if style == 'Bold' else 0x40)
    add_gasp(inst)
    inst['head'].fontRevision = 1.1
    # 去掉可变残留
    for t in ('fvar', 'gvar', 'avar', 'HVAR', 'MVAR', 'STAT', 'cvar'):
        if t in inst:
            del inst[t]
    inst.save(out)
    import os
    print(f'{out}  {os.path.getsize(out)//1024} KB  {style} {wght}', flush=True)


if __name__ == '__main__':
    script = sys.argv[1]
    for w, s in WGHTS:
        build(script, w, s)
