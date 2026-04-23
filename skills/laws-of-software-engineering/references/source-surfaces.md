# Source Surfaces

This skill is designed around the public source surfaces exposed by Laws of Software Engineering, rather than bundling the full text of every law.

## Canonical Endpoints

- Corpus API: `https://lawsofsoftwareengineering.com/api.json`
- Site map: `https://lawsofsoftwareengineering.com/sitemap.xml`
- One law, HTML: `https://lawsofsoftwareengineering.com/laws/<slug>/`
- One law, Markdown: `https://lawsofsoftwareengineering.com/laws/<slug>/index.md`

## What The API Gives You

The live API includes:
- top-level metadata: `author`, `count`, `generated`
- per-law fields such as `slug`, `title`, `description`, `group`, `experience`, `overview`, `takeaways`, `examples`, `origins`, `related`, `further_reading`, and `url`

Use the API to shortlist relevant laws, then inspect only the specific law pages you need.

## Attribution and Citation

Prefer the canonical HTML law URL in user-facing answers.

If attribution is useful, use:
- Author: Dr. Milan Milanovic
- Source: Laws of Software Engineering

If you need to quote exact wording, fetch the specific law page or markdown page and keep quotations short. Otherwise paraphrase.

## Source Policy Notes

The site's `robots.txt` declares:
- `Content-Signal: search=yes, ai-input=yes, ai-train=no`
- retrieval and citation are allowed
- AI training use is disallowed

Use the site for retrieval, lookup, and attribution. Do not treat the site as training data or bulk-republish the full corpus.

## Local Fallback

This skill ships a compact offline snapshot in [law-catalog.json](law-catalog.json) with slugs, titles, categories, experience levels, and canonical URLs.

Refresh it with:

```bash
python3 scripts/laws_api.py sync
```
