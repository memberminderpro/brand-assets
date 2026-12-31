"""Makes the PowerPoint and Word templates. Needs node with pptxgenjs and docx (set NODE_PATH)."""
import sys, pathlib, re, zipfile, subprocess, tempfile, shutil; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from art import *
THEME = dict(dk1='ink', lt1='white', dk2='blue', lt2='blue-tint', accent1='ui-blue', accent2='red', accent3='gold', accent4='ui-green', accent5='blue-mid', accent6='blue-tile', hlink='blue', folHlink='blue-mid')
def rewrite(src, dst, edit):
    with zipfile.ZipFile(src) as z, zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as o:
        for n in z.namelist():
            if not n.endswith('/'): o.writestr(n, edit(n, z.read(n)))
def theme(b):
    x = b.decode(); sch = '<a:clrScheme name="Member Minder Pro">' + ''.join(f'<a:{k}><a:srgbClr val="{C[v][1:]}"/></a:{k}>' for k, v in THEME.items()) + '</a:clrScheme>'
    x = re.sub(r'<a:clrScheme.*?</a:clrScheme>', sch, x, flags=re.S); return re.sub(r'(<a:theme [^>]*?name=")[^"]*', r'\1Member Minder Pro', x).encode()
def slides(n, b):
    if re.fullmatch(r'ppt/theme/theme\d+\.xml', n): return theme(b)
    if re.fullmatch(r'ppt/slideLayouts/slideLayout\d+\.xml', n):  # titles turn into capitals by themselves
        def cap(m): return re.sub(r'<a:defRPr (?![^>]*cap=)', '<a:defRPr cap="all" ', m[0]) if 'type="title"' in m[0] else m[0]
        def round_(m): return m[0] if '<p:ph' in m[0] else re.sub(r'<a:prstGeom prst="rect">\s*<a:avLst\s*(/>|>\s*</a:avLst>)', '<a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val 3500"/></a:avLst>', m[0])
        return re.sub(r'<p:sp>.*?</p:sp>', lambda m: round_(m) if '<p:ph' not in m[0] else cap(m), b.decode(), flags=re.S).encode()
    return b
def words(n, b):  # Office's stock colors and fonts give way to the brand's
    if n == 'word/theme/theme1.xml':
        x = theme(b).decode()
        for tag, font in (('majorFont', 'Syne'), ('minorFont', 'Plus Jakarta Sans')): x = re.sub(rf'(<a:{tag}><a:latin typeface=")[^"]*"[^/]*/>', rf'\1{font}"/>', x)
        return x.encode()
    if n == 'word/styles.xml':
        for old, new in ((b'2E74B5', 'blue'), (b'1F4D78', 'blue'), (b'44546A', 'ink-soft')): b = b.replace(old, C[new][1:].encode())
    return b
def template(src, dst, old, new): rewrite(src, dst, lambda n, b: b.replace(old, new) if n == '[Content_Types].xml' else b); assert new in zipfile.ZipFile(dst).read('[Content_Types].xml')
if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t); jobs = []
        def pic(name, w, h, body): (t/f'{name}.svg').write_text(svg(w, h, body)); jobs.append((t/f'{name}.svg', t/f'{name}.png', w, h, 1, True))
        for n, f in (('logo-white', 'no-tagline-white'), ('logo-color', 'no-tagline-color'), ('logo-white-full', 'white'), ('logo-color-full', 'color')):
            f = LOGO/f'mmp-logo-{f}.svg'; W, Hh, _ = master(f); pic(n, 1400, round(1400*Hh/W), place(f, 0, 0, w=1400))
        for c in ('white', 'color'): pic('icon-'+('red' if c == 'color' else c), 698, 800, place(SYM/f'mmp-icon-{c}.svg', 0, 0, w=698))
        for n, c in (('blue', 'blue-tile'), ('red', 'red-dark')): pic(f'art-{n}', 960, 1320, place(SYM/'mmp-icon-white.svg', 40, 60, h=2150, fill=C[c]))
        shots(jobs); O = K/'templates'
        (O/'slides').mkdir(parents=True, exist_ok=True); (O/'documents').mkdir(exist_ok=True); (O/'social-posts').mkdir(exist_ok=True)
        subprocess.run(['node', str(H/'make_slides.js'), str(t), str(t)], check=True)
        rewrite(t/'mmp-slides.pptx', O/'slides/mmp-slides.pptx', slides); rewrite(t/'mmp-social-posts.pptx', O/'social-posts/mmp-social-posts.pptx', slides)
        P1, P2 = b'presentationml.presentation.main+xml', b'presentationml.template.main+xml'; template(O/'slides/mmp-slides.pptx', O/'slides/mmp-slides.potx', P1, P2)
        if (H/'make_documents.js').exists():
            subprocess.run(['node', str(H/'make_documents.js'), str(t), str(t)], check=True)
            for n in ('mmp-letterhead', 'mmp-document'):
                rewrite(t/f'{n}.docx', O/f'documents/{n}.docx', words); template(O/f'documents/{n}.docx', O/f'documents/{n}.dotx', b'wordprocessingml.document.main+xml', b'wordprocessingml.template.main+xml')
