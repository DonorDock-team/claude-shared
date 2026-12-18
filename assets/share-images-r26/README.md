# r26 share images (Open Graph)

Share images for donordock.com main pages in the r26 brand (Dec 2026 refresh). 2400x1260 JPG (1200x630 at 2x).

- Layout: white blueprint grid (or deep #2B2458 panel), Geist, one highlighted phrase per headline, new-app screenshots.
- File names: `r26-share-<page>-2026-12-17.jpg`. `default` is for pages without their own image.
- Generator: `generator/og_configs.py` holds each page's copy, `og_template.py` the layout. Run `python3 og_build.py [slug...]` then `node og_shoot.js` (Playwright). App screenshots come from the Kit app script via `app-screenshot.js` (see project notes).
