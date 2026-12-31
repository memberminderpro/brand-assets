"""Write brand.yaml and brand.tokens.json from values.json."""
import json, math, pathlib
H = pathlib.Path(__file__).resolve().parent; K = H.parent
V = json.loads((H/'values.json').read_text()); C = V['colors']

def rgb(h): return [int(h[i:i+2], 16) for i in (1, 3, 5)]
def lin(c): c /= 255; return c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4
def lum(h): r, g, b = map(lin, rgb(h)); return .2126*r+.7152*g+.0722*b
def contrast(a, b): x, y = sorted((lum(a), lum(b))); return (y+.05)/(x+.05)
def oklch(h):
    r, g, b = map(lin, rgb(h))
    l = (.4122214708*r+.5363325363*g+.0514459929*b)**(1/3)
    m = (.2119034982*r+.6806995451*g+.1073969566*b)**(1/3)
    s = (.0883024619*r+.2817188376*g+.6299787005*b)**(1/3)
    L = .2104542553*l+.7936177850*m-.0040720468*s
    A = 1.9779984951*l-2.4285922050*m+.4505937099*s
    B = .0259040371*l+.7827717662*m-.8086757660*s
    c = math.hypot(A, B); hue = math.degrees(math.atan2(B, A)) % 360 if c > .0005 else 0
    return f"oklch({L:.4f} {c:.4f} {hue:.2f})"

for a, b, _, need in V['pairs']:
    assert contrast(C[a][0], C[b][0]) >= need, (a, b)

def tok(h, d): return {"$value": {"colorSpace": "srgb", "components": [round(x/255, 4) for x in rgb(h)], "hex": h.lower()}, "$description": d}
def ref(n, d): return {"$value": "{color.%s}" % n, "$description": d}
def dim(v, u='px'): return {"$value": {"value": v, "unit": u}}

def main():
    slug = lambda f: f.lower().replace(' ', '-')
    color = {"$type": "color"}
    for n, (h, name, use) in C.items():
        t = tok(h, f"{name}. {use}")
        t["$extensions"] = {"com.memberminderpro": {"rgb": "rgb(%d, %d, %d)" % tuple(rgb(h)), "oklch": oklch(h)}}
        color[n] = t
    color["light"] = {"$description": "The default look", "background": ref("white", "Page"), "panel": ref("blue-tint", "Cards"),
        "heading": ref("blue", "Headings"), "text": ref("ink", "Body text"), "text-soft": ref("ink-soft", "Secondary text"),
        "accent": ref("red", "Accent text"), "border": ref("blue-light", "Dividers"), "button": ref("gold", "Button"), "button-text": ref("gold-dark", "Button text")}
    color["dark"] = {"$description": "For dark sections, slides, banners and social posts. Not a full dark mode.", "background": ref("blue", "Dark section"),
        "panel": ref("blue-dark", "Dark panel"), "heading": ref("white", "Headings"), "text": ref("white", "Body text"), "text-soft": ref("blue-light", "Secondary text"),
        "link": ref("ui-blue", "Links, icons, chart lines"), "label": ref("gold", "Small labels, highlights"), "positive": ref("ui-green", "Positive status"),
        "border": ref("blue-mid", "Dividers, never text"), "button": ref("gold", "Button"), "button-text": ref("gold-dark", "Button text")}
    T, L = V['type'], V['layout']
    fams = {"heading": ["Syne", "Arial", "sans-serif"], "body": ["Plus Jakarta Sans", "Arial", "sans-serif"], "code": ["JetBrains Mono", "Menlo", "monospace"]}
    famkey = {v[0]: k for k, v in fams.items()}
    d = {"$description": f"Member Minder Pro design tokens, kit {V['version']}. Format: Design Tokens 2025.10. Logos and usage rules are in brand.yaml. Print colors (CMYK, Pantone) are not set.",
         "color": color,
         "font-family": {"$type": "fontFamily", **{k: {"$value": v} for k, v in fams.items()}},
         "font-size": {"$type": "dimension", **{k: dim(v[2]) for k, v in T.items()}},
         "typography": {"$type": "typography", **{k: {"$value": {"fontFamily": "{font-family.%s}" % famkey[v[0]], "fontWeight": v[1], "fontSize": "{font-size.%s}" % k,
              "letterSpacing": {"value": v[4], "unit": "px"}, "lineHeight": round(v[3]/v[2], 3)}, "$description": v[6] + (", uppercase" if v[5] == "uppercase" else "")} for k, v in T.items()}},
         "space": {"$type": "dimension", "gutter-min": dim(L['gutter_min_rem'], 'rem'), "gutter-max": dim(L['gutter_max_rem'], 'rem'),
                   "section-min": dim(L['section_min_rem'], 'rem'), "section-max": dim(L['section_max_rem'], 'rem'),
                   "button-y": dim(L['button_pad_y']), "button-x": dim(L['button_pad_x'])},
         "radius": {"$type": "dimension", "button": dim(L['button_radius'])},
         "border-width": {"$type": "dimension", "button": dim(L['button_border'])},
         "size": {"$type": "dimension", "content": dim(L['content']), **{k + "-min": dim(v[0]) for k, v in V['logo_min'].items()}}}
    (K/'brand.tokens.json').write_text(json.dumps(d, indent=2) + '\n')

    y = [f"# Member Minder Pro brand file, kit {V['version']}", "#", "# File paths start at the top of the downloaded kit folder.",
         "# Exact colors, sizes and spacing: brand.tokens.json.", "#", "# meta, logo, color and typography follow the brand.yml format.",
         "# Everything under mmp_rules is our own layout.", "", "meta:", "  name:", '    full: "Member Minder Pro, LLC"', "    short: Member Minder Pro",
         "  description: Membership software for service organizations. Parent company of DACdb and iMembersDB.", "  link:", f"    home: {V['website']}", "", "logo:", "  images:"]
    alt = "Member Minder Pro. Powering DACdb and iMembersDB"
    for n, p, a in [("color", "logo/svg/mmp-logo-color.svg", alt), ("white", "logo/svg/mmp-logo-white.svg", alt),
                    ("short-color", "logo/svg/mmp-logo-no-tagline-color.svg", "Member Minder Pro"), ("short-white", "logo/svg/mmp-logo-no-tagline-white.svg", "Member Minder Pro"),
                    ("symbol-red", "icon/symbol/svg/mmp-icon-color.svg", "Member Minder Pro"), ("symbol-white", "icon/symbol/svg/mmp-icon-white.svg", "Member Minder Pro"),
                    ("icon", "icon/long-shadow/rounded/svg/mmp-icon-shadow-white-on-blue-rounded.svg", "Member Minder Pro")]:
        y += [f"    {n}:", f"      path: {p}", f"      alt: {a}"]
    y += ['  # "light" is the file for light backgrounds, "dark" for dark backgrounds.', "  small:", "    light: symbol-red", "    dark: symbol-white", "  medium:", "    light: short-color", "    dark: short-white",
          "  large:", "    light: color", "    dark: white", "", "color:", "  palette:"]
    y += [f'    {n}: "{v[0]}"' for n, v in C.items()]
    y += ["  background: white", "  foreground: ink", "  primary: blue", "  secondary: red", "  tertiary: gold", "  success: ui-green", "  info: ui-blue", "  light: blue-tint", "  dark: blue", "",
          "typography:", "  fonts:", "    - family: Syne", "      source: file", "      files:", "        - path: fonts/Syne/Syne-Regular.ttf", "          weight: 400",
          "        - path: fonts/Syne/Syne-Bold.ttf", "          weight: 700", "    - family: Plus Jakarta Sans", "      source: file", "      files:"]
    for f, w, s in [("Regular", 400, 0), ("Italic", 400, 1), ("Bold", 700, 0), ("BoldItalic", 700, 1)]:
        y += [f"        - path: fonts/Plus-Jakarta-Sans/PlusJakartaSans-{f}.ttf", f"          weight: {w}"] + (["          style: italic"] if s else [])
    y += ["    - family: JetBrains Mono", "      source: file", "      files:", "        - path: fonts/JetBrains-Mono/JetBrainsMono-Regular.ttf", "          weight: 400",
          "  base:", "    family: Plus Jakarta Sans", "    weight: 400", "    size: 18px", "    line-height: 1.378", "  headings:", "    family: Syne", "    weight: 700", "    color: blue",
          "  monospace: JetBrains Mono", "", "mmp_rules:", "  names:", '    first_mention: "Member Minder Pro, LLC"', "    later: [Member Minder Pro, MMP, MMPro]", "    products: [DACdb, iMembersDB, DACdb Plus]",
          '    never: ["MemberMinder Pro", "DACDB", "iMembersdb in written text", "DACdbPlus in written text"]', "  logo:", "    clear_space: one head from the icon on every side, about a quarter of the logo's height", "    smallest_width:"]
    y += [f"      {k}: {{screen: {v[0]}px, print: {v[1]}mm}}" for k, v in V['logo_min'].items()]
    y += ["    print_sizes: calculated, confirm with a printer's proof", "    icon_colors: one color only. blue, red or white. black for one-color print",
          "    long_shadow: standalone icon only, never inside a logo", "  headings: uppercase", "  color_pairs:"]
    y += [f"    - {{text: {a}, background: {b}, use: \"{u}\", contrast: {contrast(C[a][0], C[b][0]):.2f}}}" for a, b, u, _ in V['pairs']]
    y += ["  never_pairs:"] + [f"    - {{text: {a}, background: {b}, why: \"{u}\", contrast: {contrast(C[a][0], C[b][0]):.2f}}}" for a, b, u in V['never_pairs']]
    y += ["  app_screens:", "    - Real product screenshots only. Never invented or generated screens.", "    - Sample data only. No real member names, emails, photos or payment details.",
          "    - Only in content that explains what the software does.", "  print_colors: not set. CMYK and Pantone values wait for a printer's proof."]
    (K/'brand.yaml').write_text('\n'.join(y) + '\n')
if __name__ == '__main__': main()
