# ncg-ewmc

Static bilingual GitHub Pages replacement for **East West Mining Corp (EWMC)** (`ewmc.ca`), a Groupe GESTNORD division.

- **Preview:** https://adamnormand.github.io/ncg-ewmc/
- **Structure:** French (`/fr/`) and English (`/en/`) static HTML with self-hosted Manrope fonts and local images under `assets/`, plus redirect stubs for legacy WordPress URLs.
- **Rebuild:** `python3 tools/build.py`
- **Cutover:** Add a `CNAME` file containing `ewmc.ca` and point Cloudflare DNS to GitHub Pages when ready.
