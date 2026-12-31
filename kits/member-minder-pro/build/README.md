# Building the kit

`values.json` holds every color, font size and measurement. These scripts turn it into the kit. Logos and icons come from
`img/` and are never changed here.

Python packages: fonttools, brotli, uharfbuzz, pillow, pymupdf, python-pptx, python-docx, lxml, PyYAML.
Node packages: pptxgenjs, docx. Pictures and the guide need Google Chrome.

| Run | Makes |
|---|---|
| `python make_values.py` | `brand.yaml`, `brand.tokens.json` |
| `python make_fonts.py <folder with the original fonts>` | `fonts/` (only when a font changes) |
| `python make_art.py` | Browser and app icons, social pictures, email pictures |
| `python make_posts.py` | Social posts and web banners |
| `node make_slides.js`, `node make_documents.js`, then `python make_office.py` | Slides, posts deck, letterhead, document |
| `python make_signature.py` | Email signature |
| `python make_guide.py` | Brand guide PDF. Run it after the pictures |
| `python package.py <output folder>` | Checks everything, then makes the downloads |

After a change: raise `version` and `date` in `values.json`, add a line to `CHANGELOG.md`, run the scripts, and open the
results. Don't add the downloads to this repository. They go in a GitHub release.
