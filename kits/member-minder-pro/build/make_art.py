"""Browser and app icons, social pictures, email pictures."""
import sys, pathlib, json; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from art import *
# --- browser and app icons
W = K/'icon/web-and-app'; W.mkdir(parents=True, exist_ok=True)
fig = ''.join(f'<circle cx="{x}" cy="{y}" r="1.5"/><rect x="{x-2}" y="{y+2.5}" width="4" height="7" rx="2"/>' for x, y in ((3, 3.5), (13, 3.5), (8, 4.5)))
(W/'favicon.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16"><title>Member Minder Pro</title><rect width="16" height="16" rx="3" fill="{C["blue"]}"/><g fill="#FFFFFF">{fig}</g></svg>\n')
sq = SHADOW/'square/svg/mmp-icon-shadow-white-on-blue-square.svg'
shots([(W/'favicon.svg', W/f'favicon-{s}.png', s, s, 1, True) for s in (16, 32, 48)] +
      [(sq, W/f'{n}.png', s, s, 1, False) for n, s in (('apple-touch-icon', 180), ('android-chrome-192', 192), ('android-chrome-512', 512), ('maskable-512', 512), ('mstile-150', 150), ('app-store-1024', 1024))])
ims = [Image.open(W/f'favicon-{s}.png') for s in (16, 32, 48)]
ims[2].save(W/'favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)], append_images=ims[:2])
(W/'site.webmanifest').write_text(json.dumps({"name": "Member Minder Pro", "short_name": "MMP", "icons": [
    {"src": "/android-chrome-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/android-chrome-512.png", "sizes": "512x512", "type": "image/png"},
    {"src": "/maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}], "theme_color": C['blue'], "background_color": C['blue'], "display": "standalone"}, indent=2) + '\n')
# --- social pictures
S = K/'social'; S.mkdir(exist_ok=True); LINE = "Membership Engagement That Just Works!"
def cover(w, h, dark, lw, big=False):
    logo = LOGO/('mmp-logo-no-tagline-white.svg' if dark else 'mmp-logo-no-tagline-color.svg'); LW, LH, _ = master(logo); lh = lw*LH/LW
    size = lw*.0445; gap = lh*.55; top = (h-lh-gap-size*.75)/2; x = (w-lw)/2
    mh = min(h*1.45, (w-x-lw-lh*.4)/.42)  # the art stays out of the logo's clear space
    body = f'<rect width="{w}" height="{h}" fill="{C["blue"] if dark else C["white"]}"/>'
    body += place(SYM/'mmp-icon-white.svg', w-mh*.42, h-mh*.6, h=mh, fill=C['blue-tile'] if dark else C['blue-tint'])
    body += place(logo, x, top, w=lw) + text(LINE, w/2, top+lh+gap+size*.72, size, 'body', C['blue-light'] if dark else C['blue'], 'middle')
    return svg(w, h, body)
jobs = []
for n, w, h, lw in (('linkedin-cover', 1584, 396, 640), ('facebook-cover', 1640, 624, 800), ('x-header', 1500, 500, 680), ('link-preview', 1200, 630, 640), ('x-link-preview', 1200, 600, 640)):
    for d in ('dark', 'light'):
        f = S/f'mmp-{n}-{d}-{w}x{h}.svg'; f.write_text(cover(w, h, d == 'dark', lw)); jobs.append((f, f.with_suffix('.png'), w, h, 1, False))
(S/'mmp-profile-picture.svg').write_text(sq.read_text())
jobs += [(sq, S/f'mmp-profile-picture-{s}x{s}.png', s, s, 1, False) for s in (400, 800)]
# --- email pictures (double size, shown at half)
E = K/'email'; E.mkdir(exist_ok=True)
for d in ('dark', 'light'):
    dark = d == 'dark'; w, h = 1200, 300; logo = LOGO/('mmp-logo-white.svg' if dark else 'mmp-logo-color.svg')
    body = f'<rect width="{w}" height="{h}" fill="{C["blue"] if dark else C["blue-tint"]}"/>' + place(SYM/'mmp-icon-white.svg', 1010, 52, h=430, fill=C['blue-tile'] if dark else C['blue-light'])
    LW, LH, _ = master(logo); lw = 560; body += place(logo, 60, (h-lw*LH/LW)/2, w=lw)
    f = E/f'mmp-email-header-{d}-1200x300.svg'; f.write_text(svg(w, h, body)); jobs.append((f, f.with_suffix('.png'), w, h, 1, False))
LW, LH, _ = master(LOGO/'mmp-logo-color.svg'); lh = 520*LH/LW; c = 8; w, h = round(520+2*c), round(lh+2*c)
f = E/f'mmp-email-signature-logo-{w}x{h}.svg'  # a thin white margin keeps the left edge in line with the text, and keeps the logo readable when a mail app turns the page dark
f.write_text(svg(w, h, f'<rect width="{w}" height="{h}" fill="#FFFFFF"/>' + place(LOGO/'mmp-logo-color.svg', c, c, w=520))); jobs.append((f, f.with_suffix('.png'), w, h, 1, False))
shots(jobs)
for j in jobs:
    jpg(j[1])
print(len(jobs), 'pictures')
