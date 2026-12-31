# Member Minder Pro brand kit

Logos, icons, colors, fonts, templates and rules for Member Minder Pro, LLC. Start with `member-minder-pro-brand-guide.pdf`.

All paths on this page are inside the downloaded kit. In the `brand-assets` repository, the logos and icons stay in
their usual place, and the download puts everything together:

| In the download | In the repository |
|---|---|
| `logo/` | `img/logos/member-minder-pro/` |
| `icon/symbol/` | `img/icons/brandmark/` |
| `icon/long-shadow/` | `img/icons/long-shadow/` |
| Everything else | `kits/member-minder-pro/` |

## Which file to use

| Need | File |
|---|---|
| Colors, fonts, sizes and rules, with pictures | `member-minder-pro-brand-guide.pdf` |
| The same values in one text file | `brand.yaml` |
| Exact values for design tools and code | `brand.tokens.json` |
| Logo with the third line, 260 px wide or more | `logo/svg/mmp-logo-color.svg` on light, `logo/svg/mmp-logo-white.svg` on dark |
| Logo without the third line, 120 px wide or more | `logo/svg/mmp-logo-no-tagline-color.svg` on light, `logo/svg/mmp-logo-no-tagline-white.svg` on dark |
| One-color logo | `logo/svg/mmp-logo-blue.svg`, `logo/svg/mmp-logo-black.svg`, `logo/svg/mmp-logo-no-tagline-red.svg` |
| Logo as PNG (transparent), JPEG or print PDF | `logo/png/`, `logo/jpeg/`, `logo/print/` |
| Icon with no background | `icon/symbol/svg/` |
| Icon with a long shadow | `icon/long-shadow/`: `circle`, `rounded` or `square` |
| Browser, phone and app icons | `icon/web-and-app/` (see `icon/README.txt`) |
| Profile picture, covers and link previews | `social/` |
| Email header and signature | `email/` |
| Slides | `templates/slides/mmp-slides.potx` (template) or `.pptx` |
| Letter | `templates/documents/mmp-letterhead.dotx` or `.docx` |
| Document | `templates/documents/mmp-document.dotx` or `.docx` |
| Social posts | `templates/social-posts/mmp-social-posts.pptx` to edit; the pictures show the layouts |
| Web banner | `templates/web-banner/` |
| Fonts | `fonts/` (see `fonts/README.txt`) |

## Rules to remember

- **Name:** write "Member Minder Pro, LLC" the first time. After that, use Member Minder Pro, MMP or MMPro.
- **Products:** write DACdb, iMembersDB and DACdb Plus. Only the logo artwork shows "iMembersdb".
- **Logo:** use the real file. Leave empty space as wide as one head from the icon on every side. Don't stretch, tilt or
  recolor it, and don't add effects.
- **Icon:** one color only. A long-shadow icon stands alone and never goes inside a logo.
- **On red:** white text and the white logo only.
- **On gold buttons:** dark gold text, `#4E3600`.
- **Never** put brand red on brand blue.
- **Software pictures:** real screenshots with sample data only, and only in content about what the software does.

| Smallest width | On screen | In print |
|---|---|---|
| Logo with the third line | 260 px | 50 mm |
| Logo without the third line | 120 px | 25 mm |
| Symbol | 24 px | 6 mm |
| Long-shadow icon | 48 px | 12 mm |

The print sizes are calculated. Confirm them on a printed proof.

## Main colors

| Color | Hex | Use |
|---|---|---|
| Brand blue | `#1E224E` | Logo, headings, dark backgrounds |
| Brand red | `#841C30` | Logo, strong accents, red panels |
| Gold | `#C9A967` | Buttons and highlights |
| UI Blue | `#8DAFD3` | Shapes, icons and charts; links on dark |
| UI Green | `#60A489` | Positive status and charts |
| Ink | `#030305` | Body text on light |

The guide has every color, with the text and background pairs that are easy to read.

## Before you use the templates

- Install the fonts first, then open the Word and PowerPoint files.
- Replace all text in [brackets] and all sample text.
- **Large numbers:** Syne's numbers move up and down. In Word and PowerPoint, use Plus Jakarta Sans Bold for them. On the
  web, set `font-variant-numeric: lining-nums`.
- **Email signature:** open `email/mmp-email-signature.html` in a browser, change the text, then copy it into your mail
  app. The logo loads from the `brand-assets` repository.

## Not decided yet

- **Browser icon:** `favicon.svg`, `favicon.ico` and the `favicon-*.png` files are a proposal. The icon's thin lines
  disappear at 16 px, so this version uses solid shapes. It needs approval before use.
- **Print colors:** there are no CMYK or Pantone values. Files are RGB. Ask the print shop to convert and proof them.
- **Voice:** there is no approved voice guide.
- **Proposed values:** the 20 px line height for small text and the 16/24 px code size did not come from the website.

## Changing the kit

`build/values.json` holds the values. Change it there, then run the scripts in `build/` (see `build/README.md`). Never edit
`brand.yaml`, `brand.tokens.json` or a picture by hand.
