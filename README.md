# StagePlot website

Static site for StagePlot, the input list and stage plot app for Android.

- `index.html`: landing page
- `privacy.html`, `terms.html`: legal pages linked from the app
- `assets/`: images and the sample rider PDF

Hosted on Cloudflare Pages. No build step: framework preset None, output directory is the repo root.

## Blog

Each post is a folder under `blog/` with its own `index.html`, so it gets a clean URL like `/blog/how-to-make-an-input-list/`.

To add a post:

1. Copy `blog/how-to-make-an-input-list/` to a new folder named after the post (lowercase, hyphens).
2. In the new `index.html`, update the title, description, canonical and og:url, the JSON-LD block, the date and the article text.
3. Add a card for it at the top of the list in `blog/index.html`.
4. Add its URL to `sitemap.xml`.
