"""Social posts and website banners. Text stays live in the SVG so people can edit it; PNG and JPG are examples of the result."""
import sys, pathlib, html; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from art import *
import tempfile
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else K/'templates'
REAL = len(sys.argv) > 2   # test run with real sentences
CSS = ''.join(f"@font-face{{font-family:'{f}';font-weight:{w};src:url('{(K/p).as_uri()}')}}" for f, w, p in (
    ('Syne', 700, 'fonts/Syne/Syne-Bold.ttf'), ('Plus Jakarta Sans', 400, 'fonts/Plus-Jakarta-Sans/PlusJakartaSans-Regular.ttf'), ('Plus Jakarta Sans', 700, 'fonts/Plus-Jakarta-Sans/PlusJakartaSans-Bold.ttf')))
NUM = ' style="font-variant-numeric:lining-nums"'  # full-height digits in capital headlines
def t(lines, x, y, size, fill, lead=1.2, head=False, bold=False, anchor='start', id=''):
    fam = "Syne, Arial, sans-serif" if head else "'Plus Jakarta Sans', Arial, sans-serif"; lines = [lines] if isinstance(lines, str) else lines
    sp = ''.join(f'<tspan x="{x}" dy="{0 if i == 0 else round(size*lead, 1)}">{html.escape(l.upper() if head else l)}</tspan>' for i, l in enumerate(lines))
    return f'<text id="{id}" x="{x}" y="{y}" font-family="{fam}" font-weight="{700 if head or bold else 400}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{NUM if head else ""}>{sp}</text>'
def rect(w, h, c): return f'<rect width="{w}" height="{h}" fill="{c}"/>'
def logo(kind, x, y, w): return place(LOGO/f'mmp-logo-no-tagline-{kind}.svg', x, y, w=w)
def button(x, y, s, w, size=30):
    h = size*2.2; return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{size*.28:.1f}" fill="{C["gold"]}"/>' + t(s, x+w/2, y+h/2+size*.35, size, C['gold-dark'], bold=True, anchor='middle', id='button')
T = dict(ann=("Announcement", ["Your headline", "in two or", "three lines"], ["One or two short sentences that say", "what changed and who it helps."], "Learn more"),
         tip=("Quick tip", ["The tip as", "a short", "headline"], ["Explain the tip here in plain words.", "Keep it to three lines or fewer so", "people can read it on a phone."]), tip_tall=["Explain the tip here in plain", "words. Keep it to five lines or", "fewer so people can read it", "on a phone."],
         ev=("Join us", ["Event name", "on two lines"], "Day, Month 00", "0:00 PM Eastern, online", ["One sentence on what people", "will learn or do."], "Save your seat"),
         pro=("Product name", ["What it helps", "people do"], ["One sentence about the feature shown."]),
         ban=("Small label", ["Banner headline", "on two lines"], ["One short sentence that supports it."], "Learn more"))
if REAL: T = dict(ann=("Announcement", ["Membership", "engagement", "that just works"], ["DACdb and iMembersDB bring your club,", "district and members together."], "See how it works"),
         tip=("Quick tip", ["Welcome new", "members in", "the first week"], ["Send a short hello, share the next", "meeting date and introduce one", "member they should meet."]), tip_tall=["Send a short hello, share the", "next meeting date and", "introduce one member they", "should meet."],
         ev=("Join us", ["Membership", "engagement 101"], "Wednesday, September 30", "12:30 PM Eastern, online", ["See how clubs keep members", "active, informed and involved."], "Save your seat"),
         pro=("Ignite Mobile App", ["Your club in", "your pocket"], ["Find members, events and news on your phone."]),
         ban=("EZ Websites", ["Websites clubs", "can run themselves"], ["Built for clubs and districts, connected to DACdb."], "Learn more"))
art = {}
for w, h in ((1080, 1080), (1080, 1350)):
    M = 88; tall = h > 1100; dy = 150 if tall else 0; s = f'{w}x{h}'; hs = 80
    mh = h*.62; big = lambda f: place(SYM/'mmp-icon-white.svg', w-mh*.40, h-mh*.66, h=mh, fill=f)
    k, H1, b, btn = T['ann']; y = 300+dy
    art[f'mmp-post-announcement-{s}'] = (w, h, rect(w, h, C['blue']) + big(C['blue-tile']) + logo('white', M, M, 330) + t(k, M, y, 34, C['gold'], bold=True, id='label') + t(H1, M, y+110, hs, C['white'], 1.12, True, id='headline') + t(b, M, y+110+hs*2.24+90, 36, C['blue-light'], 1.4, id='text') + button(M, y+110+hs*2.24+190, btn, 360))
    k, H1, b = T['tip']; y = 380 if tall else 340; hy = y+(130 if tall else 110); by = hy+72*2.24+(120 if tall else 90); ts = 46 if tall else 38
    b = T['tip_tall'] if tall else b
    art[f'mmp-post-tip-{s}'] = (w, h, rect(w, h, C['blue-tint']) + f'<rect x="{M}" y="230" width="{w-2*M}" height="{h-230-M}" rx="24" fill="#FFFFFF"/>' + logo('color', M, 72, 330) + t(k, M+64, y, 34, C['red'], bold=True, id='label') + t(H1, M+64, hy, 72, C['blue'], 1.12, True, id='headline') + t(b, M+64, by, ts, C['ink'], 1.45, id='text'))
    k, H1, d, tm, b, btn = T['ev']; y = 300+dy
    art[f'mmp-post-event-{s}'] = (w, h, rect(w, h, C['red']) + big(C['red-dark']) + logo('white', M, M, 330) + t(k, M, y, 34, C['white'], bold=True, id='label') + t(H1, M, y+105, 80, C['white'], 1.12, True, id='headline') + t(d, M, y+305, 46, C['white'], bold=True, id='date') + t(tm, M, y+365, 36, C['white'], id='time') + t(b, M, y+450, 36, C['white'], 1.4, id='text') + button(M, y+555, btn, 400))
    k, H1, b = T['pro']; top = 200; fh = h-560
    # frame for a real screenshot with sample data, 16:9 or taller
    frame = f'<rect id="screenshot-frame" x="{M}" y="{top}" width="{w-2*M}" height="{fh}" rx="20" fill="{C["blue-tint"]}" stroke="{C["blue-light"]}" stroke-width="2"/>' + t(["Place a real app screenshot here", "Sample data only, no member details"], w/2, top+fh/2-10, 32, C['ink-soft'], 1.5, anchor='middle', id='screenshot-note')
    art[f'mmp-post-product-{s}'] = (w, h, rect(w, h, C['white']) + logo('color', M, 72, 330) + frame + t(k, M, top+fh+80, 34, C['red'], bold=True, id='label') + t(H1, M, top+fh+165, 72, C['blue'], 1.1, True, id='headline') + t(b, M, top+fh+165+79+66, 34, C['ink'], id='text'))
for d in ('dark', 'light'):
    dk = d == 'dark'; w, h = 1600, 500; k, H1, b, btn = T['ban']
    art[f'mmp-web-banner-{d}-{w}x{h}'] = (w, h, rect(w, h, C['blue'] if dk else C['blue-tint']) + place(SYM/'mmp-icon-white.svg', 1190, 50, h=620, fill=C['blue-tile'] if dk else C['blue-light']) + t(k, 100, 110, 28, C['gold'] if dk else C['red'], bold=True, id='label') + t(H1, 100, 190, 68, C['white'] if dk else C['blue'], 1.12, True, id='headline') + t(b, 100, 330, 30, C['blue-light'] if dk else C['ink'], id='text') + button(100, 375, btn, 260, 28))
jobs = []; tmp = tempfile.TemporaryDirectory()
for n, (w, h, body) in art.items():
    f = OUT/('web-banner' if 'banner' in n else 'social-posts')/f'{n}.svg'; f.parent.mkdir(parents=True, exist_ok=True); s = svg(w, h, body); f.write_text(s)
    p = pathlib.Path(tmp.name)/f'{n}.html'; p.write_text(f'<meta charset="utf-8"><style>{CSS}body{{margin:0}}svg{{display:block}}</style>{s}'); jobs.append((p, f.with_suffix('.png'), w, h, 1, False))
shots(jobs)
for j in jobs: jpg(j[1])
print(len(jobs), 'pictures')
