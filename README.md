# Tacit on one page

Unofficial, single-file explainer of the Tacit protocol, made for
[poidh bounty #1578](https://poidh.xyz/base/bounty/1578).

## Files
- `index.html`: the whole page (no external scripts, fonts or images needed to read it)
- `og.png`: 1200x630 Open Graph image citing the bounty number
- `src.html`, `build.py`: source template. `python3 build.py https://you.github.io/tacit-explainer` sets absolute social-card URLs
- `og.py`: regenerates the image (needs Pillow and the Inter font)

## Deploy on GitHub Pages
Settings → Pages → Deploy from a branch → `main` / root.

## Sources
Primary only: github.com/z0r0z/tacit at commit ee5e192 (README, SPEC.md, whitepaper, docs/TAC.md,
docs/TACIT-BLOCKS.md, docs/DEPLOYMENTS.md, audit/AUDITS.md). Claims are the project's own; they were not
independently audited. Live contract state was not queried.

## Licence
Page code: MIT. Embedded font subsets: Lora and Inter, SIL Open Font License 1.1.
`style.py` records the one-off restyle already applied to `src.html`; do not run it again.
