import json, subprocess, datetime

def sha(p):
    r = subprocess.run(["sha256sum", p], capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"sha256sum failed for {p}: {r.stderr}")
    return r.stdout.split()[0]

E = "evidence"

artifacts = [
    {"id": "A1", "path": f"{E}/go-set/GO156-2021-ITK-sanction.pdf", "title": "G.O. (Ms) No. 156, School Education (E2) Dept (09.08.2021) — Illam Thedi Kalvi sanction", "sha256": None},
    {"id": "A2", "path": f"{E}/go-set/GO156.txt", "title": "Extracted text of GO156", "sha256": None},
    {"id": "A3", "path": f"{E}/go-set/GO105-2025-EE-extension.pdf", "title": "G.O. (Ms) No. 105, School Education (E2) Dept (11.03.2024) — Ennum Ezhuthum extension to 2026-27", "sha256": None},
    {"id": "A4", "path": f"{E}/go-set/GO105-2025-EE-extension.txt", "title": "Extracted text of GO105", "sha256": None},
    {"id": "A5", "path": f"{E}/worldbank/tn-dpl2.pdf", "title": "World Bank Program Document — Second TN Housing Sector Strengthening DPL (P178329), RI#9 planning-permission reform", "sha256": None},
    {"id": "A6", "path": f"{E}/worldbank/tn-dpl2.txt", "title": "Extracted text of tn-dpl2.pdf", "sha256": None},
    {"id": "A7", "path": f"{E}/dossier-sources/Madhi-AR-2024-25.pdf", "title": "Madhi Foundation Annual Report 2024-25 (programme scale, CSF/Koita/Maitri acknowledgements)", "sha256": None},
    {"id": "A8", "path": f"{E}/dossier-sources/tt-ee.json", "title": "Ennum Ezhuthum corpus — scraped TT/media records JSON", "sha256": None},
    {"id": "A9", "path": f"{E}/data/school-search.csv", "title": "Arappor tntenders mirror slice: SE-(RD) dept, school-titled tenders (6,521)", "sha256": None},
    {"id": "A10", "path": f"{E}/data/it-dept.csv", "title": "Arappor tntenders mirror slice: IT department tenders (86)", "sha256": None},
    {"id": "A11", "path": f"{E}/data/elcot.csv", "title": "Arappor tntenders mirror slice: ELCOT tenders (161)", "sha256": None},
    {"id": "A12", "path": f"{E}/data/school-search.csv", "title": "Arappor tntenders mirror: department/org facet inventory (141 orgs)", "sha256": None},
    {"id": "A13", "path": f"{E}/tender-slice/se-rd-full.jsonl", "title": "Full SE-(RD) tender estate dump — 47,070 records, 2020-2023 (mirror capture)", "sha256": None},
    {"id": "A14", "path": f"{E}/tender-slice/pull.log", "title": "Pull run log — 471 pages, 1 req/sec courtesy throttle", "sha256": None},
]

ledger = {
    "paper": "WP-2026-01 Privatisation Without Privatisation: School Education Under the DMK's Second Tenure (2021-2026)",
    "desk": "Aram (anti-corruption desk)",
    "generated": datetime.date.today().isoformat(),
    "sha256_manifest": "SHA256SUMS.txt",
    "note": "Every claim below cites artifact IDs; hashes pin bytes. sha256 of each artifact is recomputed at build time and mirrored in SHA256SUMS.txt.",
    "artifacts": [],
    "claims": [],
}

for a in artifacts:
    a["sha256"] = sha(a["path"])
    ledger["artifacts"].append(a)

ledger["claims"] = [
    {"id": "C1", "claim": "Illam Thedi Kalvi was sanctioned by G.O. (Ms) No. 156 (E2), dated 09.08.2021, initially to run until Dec 2021.",
     "artifacts": ["A1", "A2"], "tier": "official"},
    {"id": "C2", "claim": "Ennum Ezhuthum was extended to classes 1-5 through 2026-27 by G.O. (Ms) No. 105 (E2), dated 11.03.2024.",
     "artifacts": ["A3", "A4"], "tier": "official"},
    {"id": "C3", "claim": "The World Bank's TN Housing DPL (P178329) prior-action set includes reform of planning-permission timelines (RI#9), the permit architecture implicated in the school-recognition racket.",
     "artifacts": ["A5", "A6"], "tier": "official"},
    {"id": "C4", "claim": "Madhi Foundation's own reporting documents programme scale and funding acknowledgements (CSF, Koita, Maitri et al.) inside Ennum Ezhuthum delivery.",
     "artifacts": ["A7"], "tier": "primary-source"},
    {"id": "C5", "claim": "The Ennum Ezhuthum media/corpus record (collected coverage) supports the timeline of announcements and launch events.",
     "artifacts": ["A8"], "tier": "media-archive"},
    {"id": "C6", "claim": "6,521 school-titled tenders exist in the SE-(RD) department slice of the TN tender mirror (2020-2023), all legacy-imported.",
     "artifacts": ["A9"], "tier": "mirror-data"},
    {"id": "C7", "claim": "The IT department slice (86 tenders) shows no school-EMIS System Integrator tender under SED naming; ELCOT slice (161) shows none either.",
     "artifacts": ["A10", "A11"], "tier": "mirror-data"},
    {"id": "C8", "claim": "The full SE-(RD) estate is 47,070 records (2020: 21, 2021: 2,590, 2022: 23,736, 2023: 20,723), 100% status=Finalized, 100% carrying bid_summary_link.",
     "artifacts": ["A13", "A14"], "tier": "mirror-data"},
]

with open("LEDGER.json", "w") as f:
    json.dump(ledger, f, indent=2)

print("LEDGER.json written:", len(ledger["artifacts"]), "artifacts,", len(ledger["claims"]), "claims")
