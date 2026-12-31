---
name: member-minder-pro-brand
description: >-
  Apply the Member Minder Pro (MMP) brand: logos, colors, fonts, layout and names. Use this skill whenever someone writes, designs or reviews anything for Member Minder Pro, MMP or MMPro as a company, including social posts, emails, slides, letters, documents, web pages, ads and images, even if they don't mention the brand or a style guide. Use it to check a web page, file, screenshot or draft against the Member Minder Pro brand. Also use it for questions about Member Minder Pro colors, fonts, logo files or product names. Not for the separate DACdb, iMembersDB or IMPACT brands.
---

# Member Minder Pro brand

Make everything for Member Minder Pro look and read like the brand. Member Minder Pro, LLC makes DACdb and iMembersDB.
Those products have their own logos, and the IMPACT brands have their own kits, so don't use these colors and fonts for them.

The files in this folder are the source of truth, so use their values instead of memory or a guess:

- `brand.yaml`: logo paths, colors, fonts and rules in one text file. Read it before you design anything.
- `brand.tokens.json`: exact sizes, spacing and roles. Read it for web pages and detailed layouts.
- The logo, icon, social, email, template and font files listed below.

The full kit has more: other sizes, JPEG and print files, and the brand guide PDF. When you need a file that is not in
this folder:

1. If this folder has a `kit-location.txt`, it gives the place of the full kit on this computer. Look there first.
2. If not, find it at https://github.com/memberminderpro/brand-assets and download only what you need. The direct address
   of a file starts with https://raw.githubusercontent.com/memberminderpro/brand-assets/main/ and the folders have other
   names there:

   | In the kit | In the repository |
   |---|---|
   | `logo/` | `img/logos/member-minder-pro/` |
   | `icon/symbol/` | `img/icons/brandmark/` |
   | `icon/long-shadow/` | `img/icons/long-shadow/` |
   | Everything else | `kits/member-minder-pro/` |

   Say which files you downloaded and where you saved them.
3. If you can't download it, give the person the link to the file, so they can add it to the chat.

Do the same if you were given only this text and not the files. Until you have the real logo, leave a labeled space for it.

## How to work

1. Work out what the piece is, where it will appear and whether its background is dark or light. Light is the default.
   Dark is for sections, slides, banners and social posts. The brand has no full dark mode.
2. Pick the logo by its background and its width.
3. Build with the colors, fonts and layout rules below. Start from a template when there is one.
4. Write the words by the rules under "Words".
5. Go through "Check before you hand it over" and fix what fails.
6. Hand it over with a short note of anything you had to assume, replace or leave blank.

If a request breaks a brand rule, say which rule in one sentence and offer the closest version that follows it. The person
asking may have approval you can't see, so let them decide.

## Logo

| Use | On light | On blue, red or dark |
|---|---|---|
| Logo with the third line, 260 px wide or more | `logo/svg/mmp-logo-color.svg` | `logo/svg/mmp-logo-white.svg` |
| Logo without the third line, 120 px wide or more | `logo/svg/mmp-logo-no-tagline-color.svg` | `logo/svg/mmp-logo-no-tagline-white.svg` |
| The same, where SVG is not accepted | `logo/png/mmp-logo-color-2048.png`, `logo/png/mmp-logo-no-tagline-color-2048.png` | `logo/png/mmp-logo-white-2048.png`, `logo/png/mmp-logo-no-tagline-white-2048.png` |
| Symbol, 24 px or more | `icon/symbol/svg/mmp-icon-color.svg` (red), `icon/symbol/svg/mmp-icon-blue.svg` | `icon/symbol/svg/mmp-icon-white.svg` |
| Long-shadow icon, 48 px or more | `icon/long-shadow/rounded/svg/mmp-icon-shadow-white-on-blue-rounded.svg` | Same file |
| Social profile picture | `social/mmp-profile-picture-800x800.png` | Same file |

- Place the real file. Never type the name out as a logo, redraw it, or ask an image generator to draw it. Leave empty
  space in a generated picture and place the file on top.
- Don't stretch, tilt, recolor or rearrange it, and don't add effects.
- Leave empty space on every side as wide as one head from the icon. That is about a quarter of the logo's height. For a
  long-shadow icon, measure from the edge of the tile.
- Smallest width in print: 50 mm with the third line, 25 mm without it, 6 mm for the symbol, 12 mm for the long-shadow icon.
- The icon is one color: all blue, all red or all white. Never mix colors in it. The files with `color` in the name are red.
- A long-shadow icon stands alone. Never put it inside a logo. It also comes as `circle` and `square`, and in white on
  red, red on white and blue on white.
- Use the `black` files only for one-color jobs, such as stamps, engraving and one-ink printing.
- The browser tab icon is the long-shadow icon, white on blue, rounded: the files named `favicon`. They are the only
  long-shadow files used below 48 px.
- Alt text: "Member Minder Pro. Powering DACdb and iMembersDB" for the logo with the third line, and "Member Minder Pro"
  for the others.

## Colors

| Color | Hex | Use it for |
|---|---|---|
| Brand blue | `#1E224E` | Headings and links on light. Dark backgrounds |
| Brand red | `#841C30` | Accent headings and labels on light. Red panels |
| Gold | `#C9A967` | Main buttons. Small labels on dark |
| Dark gold | `#4E3600` | Text on gold |
| UI Blue | `#8DAFD3` | Shapes, icons and charts. Links on dark |
| UI Green | `#60A489` | Positive status and charts |
| Ink | `#030305` | Body text on light |
| Soft ink | `#3A3A3F` | Secondary text on light |
| White | `#FFFFFF` | Main background. Text on dark |
| Blue tint | `#EFF0F7` | Light cards |
| Dark panel | `#151737` | Panels on brand blue |
| Light blue | `#CFD2E6` | Secondary text on dark. Lines on light |
| Mid blue | `#6A72B0` | Borders on dark, never text |

Blue leads. Red and gold are accents, so use them in small amounts.

- On red, use only white text and the white logo.
- On gold, use dark gold text.
- Never put brand red on brand blue.
- UI Blue, gold and UI Green are too faint for text on white. Use them for text only on brand blue or the dark panel.

`brand.yaml` lists every tested pair with its contrast. Keep text at 4.5:1 or higher, and 3:1 for large text and meaningful
graphics. Don't add colors that are not in `brand.yaml`. There are no CMYK or Pantone values yet: say so, and don't convert
them yourself.

## Fonts

| Font | Use it for |
|---|---|
| Syne, bold, in capitals | Headings |
| Plus Jakarta Sans, regular and bold | All other text |
| JetBrains Mono | Code only |

- Syne's numbers move up and down. On the web, set `font-variant-numeric: lining-nums`. In Word and PowerPoint, use Plus
  Jakarta Sans Bold for large numbers.
- The font files are in `fonts/`. Install or embed them when you can. If the tool can't use them, use Arial and say so.

## Layout

- Largest web sizes in px: main heading 77.6, H2 47.37, H3 20, lead paragraph 24, text 18. Scale headings down on phones.
  Posters, slides and social pictures need their own sizes: keep the same order of importance.
- Buttons are gold with a 5 px corner radius, not pills.
- Web content is at most 1366 px wide.
- The posts and banners use a large cropped symbol as quiet background art. Keep it away from the logo and the text.

## Words

- **Company:** write "Member Minder Pro, LLC" the first time in each piece. After that, use Member Minder Pro, MMP or MMPro.
- **Products:** DACdb, iMembersDB, and DACdb Plus with the space. The logo artwork shows "iMembersdb". Only the artwork may.
- **There is no approved voice guide.** Write short, clear, friendly sentences and follow any sample the person gives you.
  Don't present a tone or slogan as official.
- The website is https://www.memberminderpro.com.
- Don't make up facts. Prices, dates, member numbers, results, quotes, names, phone numbers and addresses come from the
  person asking. Mark a missing one clearly, like `[event date]`.
- **Pictures of the software:** use real screenshots only, never invented or generated screens. Show sample data only, with
  no real member names, emails, photos or payment details. Use them only in content that explains what the software does.

## Common jobs

- **Slides:** start from `templates/slides/mmp-slides.pptx`.
- **Letter or document:** start from `templates/documents/mmp-letterhead.docx` or `templates/documents/mmp-document.docx`.
  The letterhead's address and phone number are blanks to fill in.
- **Social post:** start from `templates/social-posts/mmp-social-posts.pptx`. It has announcement, tip, event and product
  posts.
- **Social covers and link previews:** finished files are in `social/`, dark and light, for LinkedIn, Facebook, X and shared
  links. Use those before making a new one.
- **Email signature:** use `email/mmp-email-signature.html`.
- **HTML email:** light look, the logo as a PNG, brand fonts first with Arial after them, because many email apps block web
  fonts. Gold button with dark gold text.
- **Web page:** take sizes, spacing and roles from `brand.tokens.json`.
- **Picture prompt for an image generator:** describe the subject, deep blue surroundings and empty space for text. Ask for
  no text, no logos and no software screens in the picture.

## Check before you hand it over

- The logo is the real file, matches its background, has its empty space and is above the smallest size.
- The icon is one color, and no long-shadow icon sits inside a logo.
- Every color is a brand color, and text is easy to read on its background. No red on blue.
- Headings are Syne bold in capitals. Everything else is Plus Jakarta Sans.
- The first mention is "Member Minder Pro, LLC", and product names are written correctly.
- Software pictures are real and show no member's details.
- No invented facts. Every gap is marked, and no sample text is left.
- You said what you assumed or replaced.

## Check something that already exists

People use this before something goes live or when they review a draft. Work out how exact you can be, because it depends on
what they give you:

| They give you | How exact the check is |
|---|---|
| A web address, live or test site | The most exact. Read the page's code and styles for the real colors, fonts, sizes and logo files. If you get only the text, check the words, say that you couldn't check the design, and ask for a screenshot. |
| A code, text, Word or slide file | Exact for the words, and for the colors and fonts set in the file |
| A PDF | Good for logo choice, layout and words. Exact for colors and fonts only if you can read them from the file. |
| A screenshot or photo | Good for logo choice, layout and words. Colors, fonts and sizes are estimates: say so. |
| A link to a design tool | Open it if you can. If not, ask for a PDF of it. |

1. Compare it with the rules here and in `brand.yaml`. For a web page, use `brand.tokens.json` too.
2. Start with the result in one sentence. Then list the problems, worst first. For each one give the rule it breaks, where it
   is, and the fix with the exact value or file.
3. Report a broken rule only when a rule here or in the kit files says so. Put your own suggestions in a separate, short list.
4. Say what you could not check, and why.

This is a review. Don't change the original unless they ask you to. Don't report tone as a broken rule.

## When someone asks what you can do

Also use this when they have just added this skill or don't know what to ask. Explain each of these in plain words, with a
prompt to copy. Offer only what you can do in this app.

- **Check something:** "Check this file against the Member Minder Pro brand. List only the problems, worst first."
- **Make something:** "Make a social post for Member Minder Pro about our next webinar. Ask me for the facts you need."
- **Write or fix the words:** "Fix this text so it follows the Member Minder Pro brand, and tell me what you changed."
- **Answer a question:** "Which Member Minder Pro logo do I use on a dark background, and how small can it be?"
