"""Make install fonts (TTF) and web fonts (WOFF2) from the original variable fonts.
Usage: python make_fonts.py <folder with Syne.ttf PJS.ttf PJS-I.ttf JBM.ttf and the *-OFL.txt files>"""
import sys, pathlib, shutil
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
SRC = pathlib.Path(sys.argv[1]); K = pathlib.Path(__file__).resolve().parent.parent/'fonts'
JOBS = [("Syne", "Syne", "Syne-OFL.txt", [("Syne.ttf", 400, "Regular"), ("Syne.ttf", 700, "Bold")], [("Syne.ttf", "Syne-Variable")]),
        ("Plus Jakarta Sans", "PlusJakartaSans", "PJS-OFL.txt", [("PJS.ttf", 400, "Regular"), ("PJS-I.ttf", 400, "Italic"), ("PJS.ttf", 700, "Bold"), ("PJS-I.ttf", 700, "Bold Italic")],
         [("PJS.ttf", "PlusJakartaSans-Variable"), ("PJS-I.ttf", "PlusJakartaSans-Italic-Variable")]),
        ("JetBrains Mono", "JetBrainsMono", "JBM-OFL.txt", [("JBM.ttf", 400, "Regular"), ("JBM.ttf", 700, "Bold")], [("JBM.ttf", "JetBrainsMono-Variable")])]
for fam, ps, lic, statics, webs in JOBS:
    d = K/fam.replace(" ", "-"); (d/'web').mkdir(parents=True, exist_ok=True); shutil.copy(SRC/lic, d/'OFL.txt')
    for src, w, style in statics:
        f = instancer.instantiateVariableFont(TTFont(SRC/src), {"wght": w}); n = f['name']
        for i in (16, 17, 21, 22, 25): n.removeNames(nameID=i)
        full = fam if style == "Regular" else f"{fam} {style}"; psn = f"{ps}-{style.replace(' ', '')}"
        for i, v in ((1, fam), (2, style), (3, f"{psn};MMP kit"), (4, full), (6, psn)):
            n.removeNames(nameID=i); n.setName(v, i, 3, 1, 0x409); n.setName(v, i, 1, 0, 0)
        b, it = "Bold" in style, "Italic" in style
        o = f['OS/2']; o.usWeightClass = w; o.fsSelection = (o.fsSelection & ~0x61) | (0x20 if b else 0) | (0x01 if it else 0) | (0 if b or it else 0x40)
        f['head'].macStyle = (1 if b else 0) | (2 if it else 0)
        if 'STAT' in f: del f['STAT']
        f.save(d/f"{psn}.ttf")
    for src, out in webs:
        f = TTFont(SRC/src); f.flavor = 'woff2'; f.save(d/'web'/f"{out}.woff2")
