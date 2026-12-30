---
nrhp_ref: '98000626'
nrhp_refs_all:
- '98000626'
name: Whited, Harry L., House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 321 N. Main
gers_id: ebb37530-4bac-4d58-a32b-2ad9db0234a5
status: finished
publishable: true
held_reason: null
lon: -122.71972258000001
lat: 42.202484
eave_height_m: 4.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000626.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000626.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000626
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
model_file: models/oregon/jackson/models-by-gers/ebb37530-4bac-4d58-a32b-2ad9db0234a5.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71972258000001
  lat: 42.202484
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 010300000001000000050000007ae46abf10ae5ec0b8414871e9194540bd699f330eae5ec076c24b70ea1945403a88e7b60eae5ec0aa115553ed194540c2621e4311ae5ec0ec905154ec1945407ae46abf10ae5ec0b8414871e9194540
  bbox:
  - -122.7198036
  - 42.2024366
  - -122.7196168
  - 42.2025551
  index_anchor_offset_m: 1.66
---

# 98000626 — Whited, Harry L., House

321 N. Main, Ashland, Jackson County, Oregon.

Status **finished**. GERS `ebb37530-4bac-4d58-a32b-2ad9db0234a5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Rear ell/shed merged in rectangle, assumptive

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.3/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

Match: finished GERS ebb37530-4bac-4d58-a32b-2ad9db0234a5 (all modelled GERS ['ebb37530-4bac-4d58-a32b-2ad9db0234a5']) assumptive, old GERS ebb37530-4bac-4d58-a32b-2ad9db0234a5
Rejection/reassignment/lobe evidence:
- LOBE old ebb37530 contains exact 321 N Main 134m2 vs 89m2+veranda/bay
- 325/317 N Main candidates rejected by address sequence

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000626.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000626.pdf (cache conflation/oregon-jackson-marion/cache/98000626-*.pdf; Section 7 text read, photo pages viewed 2026-12-28)
Evidence: Queen Anne cottage 1.5st 30x32ft front-gable jerkin wing veranda belvedere cutaway bay

### Iterations
- render1 initial bespoke re-sculpt rooted in latest-Overture footprint/lobe, from text/photos
- render2 JUDGE same-agent: largest discrepancy fixed (azimuth/front, tower/pavilion/belvedere/monitor/chimney/porch-edge fixes where applicable, see script JUDGE r1 comments)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: massingRoof=3.5 openingsBays=3.5 features=3.5 materials=3.5 footprintFit=2.5 mean=3.3. Footprint-fit >=2.5 required to publish.

### Gaps
- Rear ell/shed merged in rectangle, assumptive

Result: finished models/oregon/jackson/models-by-gers/ebb37530-4bac-4d58-a32b-2ad9db0234a5.gltf bytes=41012 sha256=d0b06a2a1512e7adeaaafc516c607a1aee486a4a2bf34bf74be2c00b0ffcd539
