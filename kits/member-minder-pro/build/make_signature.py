"""Writes the email signature (HTML) from values.json."""
import json, pathlib
H = pathlib.Path(__file__).resolve().parent; K = H.parent; V = json.loads((H/'values.json').read_text()); C = {k: v[0] for k, v in V['colors'].items()}
F = "'Plus Jakarta Sans', Arial, sans-serif"
PIC = next((K/'email').glob('mmp-email-signature-logo-*.png')); W, H2 = (int(x)//2 for x in PIC.stem.rsplit('-', 1)[1].split('x'))
IMG = f'https://cdn.jsdelivr.net/gh/memberminderpro/brand-assets@main/kits/member-minder-pro/email/{PIC.name}'
def line(t, size, color, extra=''): return f'      <div style="font-family:{F};font-size:{size}px;line-height:{round(size*1.45)}px;color:{color};{extra}">{t}</div>\n'
link = f'color:{C["blue"]};text-decoration:underline;'
html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Member Minder Pro email signature</title>
</head>
<body style="margin:0;padding:16px;background:#FFFFFF;">
<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;background:#FFFFFF;">
  <tr>
    <td style="padding:0 0 10px 0;">
{line('[Your name]', 17, C['blue'], 'font-weight:bold;')}{line('[Your job title]', 14, C['ink-soft'])}{line(V['company'], 14, C['ink-soft'])}    </td>
  </tr>
  <tr>
    <td style="padding:0 0 12px 0;">
{line(f'<a href="tel:[+10000000000]" style="{link}">[Phone number]</a>', 14, C['ink-soft'])}{line(f'<a href="mailto:[your email address]" style="{link}">[your email address]</a>', 14, C['ink-soft'])}{line(f'<a href="{V["website"]}" style="{link}">memberminderpro.com</a>', 14, C['ink-soft'])}    </td>
  </tr>
  <tr>
    <td style="padding:0;">
      <a href="{V['website']}"><img src="{IMG}" width="{W}" height="{H2}" alt="Member Minder Pro. Powering DACdb and iMembersDB" style="display:block;border:0;width:{W}px;height:auto;"></a>
    </td>
  </tr>
</table>
</body>
</html>
'''
(K/'email/mmp-email-signature.html').write_text(html)
