---
nrhp_ref: '88001093'
nrhp_refs_all:
- '88001093'
name: Schoenberger, Charlie, Homestead
state: montana
county: Flathead
county_slug: flathead
city: Big Prairie
address: Glacier National Park
gers_id: 5e5cbbce-373a-4a8e-9880-85e03e1e822c
status: held
publishable: false
held_reason: 'Footprint oversize vs nomination: latest Overture 5e5cbbce is 15.9x8.5m/128.2m2 vs Section
  7 residence 19x27ft (5.8x8.2m) + east porch; site map + address confirm it is the residence site, but
  footprint-fit <2.5. Evidence-form model sculpted, held from manifest pending footprint split/rematch.'
lon: null
lat: null
eave_height_m: 5.35
total_height_m: 7.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001093.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001093.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001093
quality:
  verdict: held-unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Held status with held_reason recorded; no judge verdict or rubric scores recorded, sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: 'Footprint oversize vs nomination: latest Overture 5e5cbbce is 15.9x8.5m/128.2m2 vs Section
    7 residence 19x27ft (5.8x8.2m) + east porch; site map + address confirm it is the residence site,
    but footprint-fit <2.5. Evidence-form model sculpted, held from manifest pending footprint split/rematch.'
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/88001093.py
model_file: models/montana/flathead/models-by-gers/5e5cbbce-373a-4a8e-9880-85e03e1e822c.gltf
index: models/montana/flathead/index.yaml
---

# 88001093 — Schoenberger, Charlie, Homestead

Glacier National Park, Big Prairie, Flathead County, Montana.

Status **held** — held: Footprint oversize vs nomination: latest Overture 5e5cbbce is 15.9x8.5m/128.2m2 vs Section 7 residence 19x27ft (5.8x8.2m) + east porch; site map + address confirm it is the residence site, but footprint-fit <2.5. Evidence-form model sculpted, held from manifest pending footprint split/rematch.. GERS `5e5cbbce-373a-4a8e-9880-85e03e1e822c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001093.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001093 Schoenberger, Charlie, Homestead — REVIEW (Flathead churn 2026-12-28)**

Match: matched GERS 5e5cbbce-373a-4a8e-9880-85e03e1e822c assumptive=True tier B distanceM 22.73 areaM2 128.2
Evidence: Nearest 5e5cbbce (22.7m, 15.9x8.5m, 128.2m2) is the residence by site map (log residence north, log stable south) and contains address 10722 Inside North Fork Road, BUT footprint is ~2.7x the Section 7 core (19x27ft = 5.8x8.2m, 47.7m2) even allowing the east screened porch: oversize/overdrawn footprint; 650c6046 (31.3m, 8.0x5.3m) rejected despite matching 19x27ft dimensions: site map places the log stable south of the residence, so this is the stable, not the house; 8bf06a1a (127.8m) rejected: already in index for 88001095/86003691 McCarthy, contains McCarthy Homestead Cabin place; Result: matched-assumptive but HELD for footprint rematch/splitting; evidence-form model sculpted centred in footprint, excluded from manifest (footprint-fit <2.5)

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001093.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001093.pdf (cache conflation/flathead-churn/cache/88001093-*.pdf, text read, photos viewed)

### Iterations
- render1 SE view: east porch screen solid dark, joist ends chunky
- render2 porch screen mullions added, joists slimmed
- render3 JUDGE same-agent: east gable window + chink lines added; footprint-fit 2/5 (<2.5) demotes to held despite form pass

### Critical judge (same-agent second pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 3.5, 'features': 4, 'materials': 3.5, 'footprintFit': 2} mean 3.4. Footprint-fit >=2.5 required to publish; Schoenberger held at 2.

### Gaps
- HELD: footprint 15.9x8.5m/128.2m2 vs 19x27ft core+porch; evidence form at true size centred in footprint, excluded from manifest pending footprint split/rematch
- Log stable (contributing #2, south footprint 650c6046) not modeled
- Porch screen rhythm simplified; colours from B/W photos

Result: held models/montana/flathead/models-by-gers/5e5cbbce-373a-4a8e-9880-85e03e1e822c.gltf bytes=163540 sha256=4067893fa1ef3addf236eb5680dda4fec9df04c3b2d018432fbef19ffeb637c7 — HELD: Footprint oversize vs nomination: latest Overture 5e5cbbce is 15.9x8.5m/128.2m2 vs Section 7 residence 19x27ft (5.8x8.2m) + east porch; site map + address confirm it is the residence site, but footprint-fit <2.5. Evidence-form model sculpted, held from manifest pending footprint split/rematch.

### Independent critical judge (separate agent, 2026-12-28)
Re-read nomination cache text + viewed photo pages + render3. Scores /5 post-fix: {'massingRoof': 4.0, 'openingsBays': 3.5, 'features': 4.0, 'materials': 3.5, 'footprintFit': 2.0} mean 3.40. INDEP JUDGE render4 HELD CONFIRMED: footprint 15.9x8.5m/128.2m2 vs 19x27ft core = footprintFit 2.0 <2.5, stays held/excluded. Form fix only: window proportions shortened to 8/1 + smaller 6/1.
Render: render4
