# PDF source (not published on the site)

- `kit.html`: the 8-page PDF media kit (page III holds the numbers).
- `render.py`: renders `kit.html` to the PDF and page images (needs Python + Playwright).
- Website numbers live in the `STATS` object at the bottom of `/index.html`.

Daily update: change the figures in both files, run `render.py`, copy the PDF to
`/Sydra-Bukhari-Media-Kit.pdf`, commit, push to `main`. GitHub Pages redeploys in a minute or two.
