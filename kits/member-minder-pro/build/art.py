"""Shared drawing helpers: artwork from img/, outlined text, and export to PNG and JPG through Chrome."""
import json, re, pathlib, subprocess, tempfile, os
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image
H = pathlib.Path(__file__).resolve().parent; K = H.parent; IMG = K.parent.parent/'img'
V = json.loads((H/'values.json').read_text()); C = {k: v[0] for k, v in V['colors'].items()}
LOGO = IMG/'logos/member-minder-pro/svg'; SYM = IMG/'icons/brandmark/svg'; SHADOW = IMG/'icons/long-shadow'
FONTS = {'syne': K/'fonts/Syne/Syne-Bold.ttf', 'body': K/'fonts/Plus-Jakarta-Sans/PlusJakartaSans-Regular.ttf', 'bold': K/'fonts/Plus-Jakarta-Sans/PlusJakartaSans-Bold.ttf'}
CHROME = os.environ.get('CHROME', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')

def master(path):
    s = path.read_text(); vb = [float(x) for x in re.search(r'viewBox="([^"]+)"', s)[1].split()]
    return vb[2], vb[3], re.sub(r'<title>.*?</title>', '', re.search(r'<svg[^>]*>(.*)</svg>', s, re.S)[1])
def place(path, x, y, w=None, h=None, fill=None, opacity=None):
    W, Hh, body = master(path); s = w/W if w else h/Hh
    if fill: body = re.sub(r'fill="#[0-9A-Fa-f]{6}"', f'fill="{fill}"', body)
    return f'<g transform="translate({x:.2f} {y:.2f}) scale({s:.5f})">{body}</g>'
_c = {}
def text(s, x, y, size, font, fill, anchor='start', track=0):
    """Text as outlines, so it looks the same without the font. y is the baseline."""
    if font not in _c:
        p = str(FONTS[font]); _c[font] = (hb.Font(hb.Face(hb.Blob.from_file_path(p))), TTFont(p))
    hf, tf = _c[font]; gs = tf.getGlyphSet(); k = size/tf['head'].unitsPerEm
    b = hb.Buffer(); b.add_str(s); b.guess_segment_properties(); hb.shape(hf, b, {'lnum': True})
    w = sum(p.x_advance for p in b.glyph_positions)*k + track*(len(b.glyph_infos)-1)
    cx = x - (w/2 if anchor == 'middle' else w if anchor == 'end' else 0); pen = SVGPathPen(gs, lambda v: f'{v:.2f}'.rstrip('0').rstrip('.'))
    for i, p in zip(b.glyph_infos, b.glyph_positions):
        gs[tf.getGlyphName(i.codepoint)].draw(TransformPen(pen, (k, 0, 0, -k, cx+p.x_offset*k, y-p.y_offset*k))); cx += p.x_advance*k + track
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>'
def svg(w, h, body, title='Member Minder Pro', rx=0): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><title>{title}</title>{body}</svg>\n'

def shots(jobs):
    """job = (html or svg file, png, width, height, scale, transparent)"""
    with tempfile.TemporaryDirectory() as t:
        out = []
        for i, (src, png, w, h, scale, transparent) in enumerate(jobs):
            page = pathlib.Path(src).resolve()
            if page.suffix == '.svg':
                img = page.as_uri(); page = pathlib.Path(t).resolve()/f'{i}.html'
                page.write_text(f'<body style="margin:0;background:transparent"><img src="{img}" style="display:block;width:{w}px;height:{h}px">')
            out.append(dict(url=page.as_uri(), png=str(pathlib.Path(png).resolve()), w=w, h=h, scale=scale, transparent=transparent))
        j = pathlib.Path(t)/'jobs.json'; j.write_text(json.dumps(out)); subprocess.run(['node', str(H/'shoot.mjs'), str(j)], check=True, timeout=110)
    for (src, png, w, h, scale, transparent) in jobs:
        im = Image.open(png).convert('RGBA' if transparent else 'RGB'); assert im.size == (round(w*scale), round(h*scale)), png; im.save(png, optimize=True)
def jpg(png, out=None):
    im = Image.open(png).convert('RGB'); im.save(out or pathlib.Path(png).with_suffix('.jpg'), quality=92, subsampling=0, optimize=True)
