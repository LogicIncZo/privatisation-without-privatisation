# Privatisation Without Privatisation — WP-2026-01

Static evidence microsite for **Aram Working Paper WP-2026-01**: *Privatisation Without Privatisation: The Tamil Nadu School Education Department, 2021–26*.

**Live:** https://logicinczo.github.io/privatisation-without-privatisation/  
**Repo:** https://github.com/LogicIncZo/privatisation-without-privatisation

Published by the **Aram** desk of CashlessConsumer (Office of Srikanth L), 2 November 2026 (version 1.6 as shown on the site). The paper credits Arappor Iyakkam's methodology; it is not affiliated with them.

## Pages

| File | Contents |
|---|---|
| `index.html` | Paper landing: findings, evidence base, right-of-reply summary |
| `paper.html` | Full working paper |
| `assessment.html` | Report card / grades |
| `evidence.html` | Evidence ledger with source links and hashes |
| `method.html` | Methodology and sourcing discipline |
| `replies.html` | Right-of-reply correspondence |
| `dossiers/` | Three dossier pages: recognition scam & World Bank question, Madhi/CSF/TFI, primary-education failure ledger |
| `assets/style.css` | Hand-written site stylesheet |

## Evidence pack

- `LEDGER.json` / `evidence/LEDGER.json` — claim/artifact registry; every claim cites artifact IDs
- `SHA256SUMS.txt` — hashes pinning the evidence bytes
- `evidence/go-set/` — Tamil Nadu government orders (PDFs + extracted text)
- `evidence/study-pdfs/` — research papers and reports (RISE, NBER, JHR, ASER, World Bank, etc.)
- `evidence/data/` — tender/portal data slices (CSV/JSON)
- `evidence/dossier-sources/`, `evidence/archive/`, `evidence/tender-slice/` — supporting source material
- `build_ledger.py` — rebuilds the ledger and hash manifest
- `render_evidence.py` — regenerates the evidence HTML from the ledger/data

```sh
python3 build_ledger.py
python3 render_evidence.py
```

The site is plain static HTML/CSS with no runtime build step; open `index.html` locally or serve the directory. GitHub Pages publishes the `master` branch.

## Editorial notes

- Every figure on the site is traceable to a named source; unconsummated or blocked fetches are recorded as `not tested` rather than substituted.
- Allegations from press/ED records stay marked as allegations; the paper distinguishes official claims, court/record findings, and analysis.
- The working paper revision history lives alongside the Markdown source in the CashlessConsumer workspace (`Aram/papers/`).

Aram is CashlessConsumer's anti-corruption research desk.
