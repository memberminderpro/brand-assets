"""Check the kit, then make the downloads: the full kit, the AI skill, and the AI guide as one text file.
Usage: python package.py <output folder>"""
import json, pathlib, re, sys, tempfile, zipfile
import yaml
from PIL import Image
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from make_values import contrast
H = pathlib.Path(__file__).resolve().parent; K = H.parent; IMG = K.parent.parent/'img'
V = json.loads((H/'values.json').read_text()); HEX = {v[0].upper() for v in V['colors'].values()}; VER = V['version']
if len(sys.argv) != 2: sys.exit(__doc__)
OUT = pathlib.Path(sys.argv[1]).resolve(); OUT.mkdir(parents=True, exist_ok=True)
MAP = {'logo': IMG/'logos/member-minder-pro', 'icon/symbol': IMG/'icons/brandmark', 'icon/long-shadow': IMG/'icons/long-shadow'}
SKIP = {'.DS_Store'}
def files(d): return sorted(p for p in d.rglob('*') if p.is_file() and p.name not in SKIP and '__pycache__' not in p.parts)
kit = {p.relative_to(K).as_posix(): p for p in files(K) if p.relative_to(K).parts[0] not in ('build', 'ai-skill')}
for name, d in MAP.items(): kit |= {f'{name}/{p.relative_to(d).as_posix()}': p for p in files(d)}
SUBSET = [r'brand\.(yaml|tokens\.json)', r'logo/svg/.*', r'logo/png/mmp-logo-(no-tagline-)?(color|white)-2048\.png', r'icon/symbol/svg/.*', r'icon/long-shadow/[a-z]+/svg/.*',
          r'icon/long-shadow/rounded/png/.*-512\.png', r'icon/symbol/png/.*-512\.png', r'social/.*\.png', r'email/.*\.(png|html)', r'templates/(slides|documents|social-posts)/.*\.(pptx|docx)', r'fonts/.*\.(ttf|txt)']
skill = {n: p for n, p in kit.items() if any(re.fullmatch(r, n) for r in SUBSET)} | {'SKILL.md': K/'ai-skill/SKILL.md'}
bad = []
def need(ok, msg):
    if not ok: bad.append(msg)

# 1. every file path named in the documents exists
def paths(text): return [t for t in re.findall(r'`([\w./*-]+/[\w./*-]*)`', text) if not t.startswith(('img/', 'kits/', 'build/')) and '*' not in t]
def exists(t, names): return any(n == t or (t.endswith('/') and n.startswith(t)) for n in names)
md, readme = (K/'ai-skill/SKILL.md').read_text(), (K/'README.md').read_text()
for t in paths(md): need(exists(t, skill), f'SKILL.md names a file that is not in the skill: {t}')
for t in paths(readme): need(exists(t, kit), f'README.md names a missing file: {t}')
Y = yaml.safe_load((K/'brand.yaml').read_text()); T = json.loads((K/'brand.tokens.json').read_text())
for i in Y['logo']['images'].values(): need(i['path'] in kit, f"brand.yaml: {i['path']}")
for f in Y['typography']['fonts']:
    for x in f['files']: need(x['path'] in kit, f"brand.yaml: {x['path']}")
import pymupdf
guide = ''.join(p.get_text() for p in pymupdf.open(K/'member-minder-pro-brand-guide.pdf'))
flat = re.sub(r'\s+', '', guide)
for t in re.findall(r'(?:logo|icon|social|email|templates|fonts)/[\w./-]+?\.(?:svg|png|pptx|docx|potx|dotx|html|pdf)', flat): need(any(t.endswith(n) for n in kit), f'guide names a missing file: {t}')  # table cells can run together

# 2. values agree everywhere
for n, v in V['colors'].items():
    need(Y['color']['palette'][n] == v[0], f'brand.yaml color {n}'); need(T['color'][n]['$value']['hex'].upper() == v[0].upper(), f'token color {n}'); need(v[0].upper() in guide.upper(), f'guide has no {n} {v[0]}')
for name, text in (('SKILL.md', md), ('README.md', readme), ('signature', (K/'email/mmp-email-signature.html').read_text())):
    for h in re.findall(r'#[0-9A-Fa-f]{6}\b', text): need(h.upper() in HEX, f'{name} uses a color that is not in values.json: {h}')
for a, b, _, low in V['pairs']: need(contrast(V['colors'][a][0], V['colors'][b][0]) >= low, f'contrast {a} on {b}')
for k, (px, mm) in V['logo_min'].items():
    for name, text in (('SKILL.md', md), ('README.md', readme), ('guide', guide)): need(f'{px} px' in text and f'{mm} mm' in text, f'{name}: smallest size of {k}')
BRAND = {V['colors']['blue'][0], V['colors']['red'][0], '#FFFFFF', '#000000'}
for n, p in kit.items():
    if n.endswith('.svg') and n.startswith(('logo/', 'icon/symbol/')):
        used = {h.upper() for h in re.findall(r'#[0-9A-Fa-f]{6}\b', p.read_text())}; need(used and used <= BRAND, f'{n} uses {used}')
        if n.startswith('icon/symbol/'): need(len(used) == 1, f'{n} mixes colors')
    if n.startswith(('social/', 'email/', 'templates/')) and n.endswith('.svg'):
        used = {h.upper() for h in re.findall(r'#[0-9A-Fa-f]{6}\b', p.read_text())}; need(used <= HEX, f'{n} uses {used - HEX}')
for doc in (n for n in kit if n.endswith(('.pptx', '.potx', '.docx', '.dotx'))):
    z = zipfile.ZipFile(kit[doc]); x = ''.join(z.read(i).decode('utf8', 'ignore') for i in z.namelist() if re.match(r'(ppt/(slides|slideLayouts|slideMasters|theme)|word(/theme)?)/[^/]+\.xml$', i))
    used = {'#'+h.upper() for h in re.findall(r'(?:srgbClr val=|w:color w:val=|w:fill=)"([0-9A-Fa-f]{6})"', x)}; need(used <= HEX | {'#000000'}, f'{doc} uses {used - HEX}')

# 3. every picture opens, and its size matches its name
def check(n, f):
    if n.endswith(('.png', '.jpg', '.ico')):
        with Image.open(f) as im:
            im.load(); m = re.search(r'-(\d+)x(\d+)\.\w+$', n)
            if m: need(im.size == (int(m[1]), int(m[2])), f'{n} is {im.size}')
    elif n.endswith('.pdf'): need(len(pymupdf.open(f)) > 0, f'{n} is empty')
    elif n.endswith(('.pptx', '.potx', '.docx', '.dotx')): need(zipfile.ZipFile(f).testzip() is None, f'{n} is damaged')
if bad: sys.exit('Not packed:\n  ' + '\n  '.join(bad))

# 4. pack, then unpack in an empty folder and check again
def pack(name, root, items):
    out = OUT/name
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for n in sorted(items):
            i = zipfile.ZipInfo(f'{root}/{n}', (*map(int, V['date'].split('-')), 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED; i.external_attr = 0o644 << 16; z.writestr(i, items[n].read_bytes())
    with tempfile.TemporaryDirectory() as t:
        zipfile.ZipFile(out).extractall(t); got = {p.relative_to(pathlib.Path(t)/root).as_posix(): p for p in files(pathlib.Path(t)/root)}
        need(set(got) == set(items), f'{name}: file list differs')
        for n, p in got.items(): need(p.read_bytes() == items[n].read_bytes(), f'{name}: {n} differs'); check(n, p)
    print(f'{name}: {len(items)} files, {out.stat().st_size/1e6:.1f} MB')
pack(f'member-minder-pro-brand-kit-v{VER}.zip', 'member-minder-pro-brand-kit', kit)
pack(f'member-minder-pro-ai-skill-v{VER}.zip', 'member-minder-pro-brand', skill)
body = md.split('---\n', 2)[2].lstrip()
g = OUT/f'member-minder-pro-ai-guide-v{VER}.md'
g.write_text(body + '\n## The values file, `brand.yaml`\n\n```yaml\n' + (K/'brand.yaml').read_text() + '```\n'); print(f'{g.name}: {g.stat().st_size/1e3:.0f} KB')
if bad: sys.exit('Problems:\n  ' + '\n  '.join(bad))
print('All checks passed')
