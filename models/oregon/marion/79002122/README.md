---
nrhp_ref: '79002122'
nrhp_refs_all:
- '79002122'
name: Starkey-McCully Block
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 223-233 Commercial St., NE
gers_id: 4387dc35-bd20-4dcb-be9d-f319702358ac
status: finished
publishable: true
held_reason: null
lon: -123.04015514999999
lat: 44.942036099999996
eave_height_m: 8.8
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002122.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002122.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002122
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.3/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/marion/models-by-gers/4387dc35-bd20-4dcb-be9d-f319702358ac.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.04015514999999
  lat: 44.942036099999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 010300000001000000060000001da386808dc25ec044801d499378464031f54e6095c25ec0e884d0419778464072ca373696c25ec059541fa397784640f40478c196c25ec04e3c0c529578464052fb63108ec25ec02d5e2c0c917846401da386808dc25ec044801d4993784640
  bbox:
  - -123.0404514
  - 44.9419265
  - -123.0398866
  - 44.9421276
  index_anchor_offset_m: 1.58
---

# 79002122 — Starkey-McCully Block

223-233 Commercial St., NE, Salem, Marion County, Oregon.

Status **finished**. GERS `4387dc35-bd20-4dcb-be9d-f319702358ac`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Depth ~47m oversize rear mass in slices, assumptive

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.3/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

Match: finished GERS 4387dc35-bd20-4dcb-be9d-f319702358ac (all modelled GERS ['4387dc35-bd20-4dcb-be9d-f319702358ac', 'f1278f5b-7e65-4f41-8b12-d50116ef8e07']) assumptive, old GERS 4387dc35-bd20-4dcb-be9d-f319702358ac
Rejection/reassignment/lobe evidence:
- SLICES old 4387dc35=233 Commercial + f1278f5b=223, combined 22.5m frontage vs remaining ~21.3m
- 247 Commercial claimed neighbour rejected; GERS=233, 223 GERS in metadata

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002122.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002122.pdf (cache conflation/oregon-jackson-marion/cache/79002122-*.pdf; Section 7 text read, photo pages viewed 2026-12-28)
Evidence: 2st brick 1867 cast-iron arcade trabeated openings bracketed cornice remaining northerly 70ft

### Iterations
- render1 initial bespoke re-sculpt rooted in latest-Overture footprint/lobe, from text/photos
- render2 JUDGE same-agent: largest discrepancy fixed (azimuth/front, tower/pavilion/belvedere/monitor/chimney/porch-edge fixes where applicable, see script JUDGE r1 comments)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: massingRoof=3.5 openingsBays=3.5 features=3.5 materials=3.5 footprintFit=2.5 mean=3.3. Footprint-fit >=2.5 required to publish.

### Gaps
- Depth ~47m oversize rear mass in slices, assumptive

Result: finished models/oregon/marion/models-by-gers/4387dc35-bd20-4dcb-be9d-f319702358ac.gltf bytes=79790 sha256=e3ed1a363819a997c874a980015a281e538fe63703db5b520ee7113fdaf8e404
