import json, html

L = json.load(open("LEDGER.json"))
a, c = L["artifacts"], L["claims"]
e = html.escape

rows = []
for cl in c:
    arts = " · ".join(f'<a href="{art}" class="mono">{art}</a>' for art in cl["artifacts"]) if False else \
           " · ".join(
               next((f'<a href="{x["path"]}" class="mono">{x["id"]}</a>' for x in a if x["id"] == aid), aid)
               for aid in cl["artifacts"])
    rows.append(f'<tr><td><b>{cl["id"]}</b><br><span class="tag">{e(cl["tier"])}</span></td>'
                f'<td>{e(cl["claim"])}</td><td>{arts}</td></tr>')

arows = []
for x in a:
    arows.append(f'<tr><td><b>{x["id"]}</b></td>'
                 f'<td><a href="{e(x["path"])}" class="mono">{e(x["path"])}</a></td>'
                 f'<td>{e(x["title"])}</td>'
                 f'<td class="mono">{x["sha256"][:16]}…</td></tr>')

doc = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Evidence Ledger — WP-2026-01 · Aram</title><link rel="stylesheet" href="/assets/style.css"></head>
<body><header class="site"><div class="wrap"><h1><a href="/">WP-2026-01</a> · Evidence Ledger</h1>
<p>{len(a)} artifacts · sha256-pinned · machine ledger: <a href="LEDGER.json">LEDGER.json</a> · full hashes: <a href="SHA256SUMS.txt">SHA256SUMS.txt</a> · regenerated {L["generated"]}</p></div></header>
<main class="wrap"><h2>Claim → artifact map</h2>
<table><thead><tr><th>Claim</th><th>Statement (tier-tagged)</th><th>Artifacts</th></tr></thead><tbody>
{chr(10).join(rows)}
</tbody></table>
<h2>Artifact register</h2>
<table><thead><tr><th>ID</th><th>Path</th><th>Title</th><th>sha256 (16)</th></tr></thead><tbody>
{chr(10).join(arows)}
</tbody></table>
<p>Verify locally: <code>sha256sum -c SHA256SUMS.txt</code> from repo root. NAS 2023 state tables remain unretrievable (ncert.nic.in down at capture time, not in Wayback) — recorded as <b>not tested</b>, not load-bearing on any finding.</p>
</main><footer><div class="wrap">WP-2026-01 · Aram desk · The documents convict, not the adjectives.</div></footer></body></html>'''

open("evidence.html", "w").write(doc)
print(f"evidence.html written: {len(a)} artifacts, {len(c)} claims")
