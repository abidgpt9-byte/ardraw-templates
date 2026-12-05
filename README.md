# AR Draw Studio templates

Line-art drawings that the AR Draw Studio app downloads for tracing. Served by Cloudflare Pages (and GitHub Pages)
straight from this repository.

All drawings are original artwork made for AR Draw Studio with an AI image generator. They may be used for tracing
inside the app; do not redistribute them as your own collection.

- Catalog: `catalog.json` (the app reads this first)
- Drawings: `templates/<category>/<category>-NNN.webp` — dark lines on a transparent background, longer side 1536 px,
  lossless WebP; `…_thumb.webp` is a 256 × 256 thumbnail on white.
- `journey` in `catalog.json`: Drawing Journey chapters (ordered template ids, last = finale), managed with `tools/set_chapter.py`. Never reorder or remove stages of a published chapter.
- `_headers`: cache rules for Cloudflare Pages. `.nojekyll`: serve files as they are on GitHub Pages.

## Adding drawings

Needs Python 3 with Pillow (`pip install Pillow`).

1. Cut a sheet (black lines on white, even grid):
   `python tools/cut_sheet.py sheet.png out/ 3x3`
2. Look at every drawing in `out/` before adding it.
3. Add them to a category (new drawings are numbered after the existing ones):
   `python tools/add_templates.py . out/ cute-animals "Cute animals" - easy` (`-` keeps the category where it is; the last argument sets the difficulty for the whole sheet)
4. Commit and push. Cloudflare Pages redeploys in about a minute.

## catalog.json format

```json
{
  "version": 1,
  "updated": "2026-12-05",
  "categories": [
    {
      "id": "cute-animals",
      "name": { "en": "Cute animals", "de": "Süße Tiere" },
      "templates": [
        {
          "id": "cute-animals-001",
          "image": "templates/cute-animals/cute-animals-001.webp",
          "thumb": "templates/cute-animals/cute-animals-001_thumb.webp",
          "width": 1536,
          "height": 1536,
          "difficulty": "easy",
          "added": "2026-12-05"
        }
      ]
    }
  ]
}
```

- Paths are relative to the catalog URL.
- `name` holds one entry per language code; the app falls back to `en`.
- `difficulty` is `easy`, `medium` or `detailed` (estimated by `add_templates.py` from the amount of ink; edit if wrong).
- `version` changes only for incompatible format changes; the app ignores unknown fields.
