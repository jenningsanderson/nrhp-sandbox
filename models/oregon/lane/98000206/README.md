---
nrhp_ref: '98000206'
nrhp_refs_all:
- '98000206'
name: Shinn, Horace J. and Ann S., Cottage
state: oregon
county: Lane
county_slug: lane
city: Cottage Grove
address: 1308 Ash Ave.
gers_id: 3071015b-2e36-4da7-a180-ce5013f64b71
status: finished
publishable: true
held_reason: null
lon: -123.07066668888888
lat: 43.798761444444445
eave_height_m: 3.9
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000206.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000206.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000206
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: footprint merged/oversize vs nomination cottage
  gaps_count: 1
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.4/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/lane/models-by-gers/3071015b-2e36-4da7-a180-ce5013f64b71.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.07066668888888
  lat: 43.798761444444445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 0103000000010000000900000056197c5086c45ec004e621533ee645404af8945286c45ec000c5c89239e6454051aa33ad83c45ec04286449039e645405dcb1aab83c45ec08d3ff61f3ee645406e19cb4f85c45ec022ffcc203ee645400ffa884e85c45ec0f1129cfa40e64540202e94a787c45ec0af5120fd40e64540b5ed6aa887c45ec099a5f8533ee6454056197c5086c45ec004e621533ee64540
  bbox:
  - -123.0707799
  - 43.7986317
  - -123.0705364
  - 43.7988583
  index_anchor_offset_m: 2.66
---

# 98000206 — Shinn, Horace J. and Ann S., Cottage

1308 Ash Ave., Cottage Grove, Lane County, Oregon.

Status **finished**. GERS `3071015b-2e36-4da7-a180-ce5013f64b71`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

footprint merged/oversize vs nomination cottage

## Gaps

- NW merged block not modelled; shared polygon split needed

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.4/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

County: Lane | 1308 Ash Ave., Cottage Grove
Match: GERS 3071015b-2e36-4da7-a180-ce5013f64b71 (previous 3071015b-2e36-4da7-a180-ce5013f64b71) distanceM 0.0 areaM2 307.9 19.6x25.2m latest Overture 2026-12-16.0 +1km envelope
Rejection/reassignment/lobe: Current 3071015b named Shinn Cottage contains exact 1308 Ash Ave point inside; L polygon south block 13x15.4m delineated cottage+turret+veranda, NW block rejected rear/garage mass Birch Ave Dental/South Lane Mental Health named rejected

Evidence: Queen Anne 1.5st hip octagonal SE turret conical cap wrap veranda S+E cant bays E dormer patterned frieze
Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000206.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000206.pdf (cache conflation/oregon-clackamas-lane-yamhill/cache/98000206-*.pdf, text read, photos viewed; embedded-photo label where applicable)

### Iterations
- render1 bespoke re-sculpt from text/photos rooted in latest footprint/delineated lobe
- render2 same-agent critical judge fix (see script JUDGE r1 comment)

### Critical judge (same-agent, depth 2/2 — NOT independent review)
Scores /5 massingRoof/openingsBays/features/materials/footprintFit: (3.5, 3, 4, 3.5, 3) mean 3.4. Footprint-fit >=2.5 required to publish.

### Gaps
- NW merged block not modelled; shared polygon split needed

Result: finished models/oregon/lane/models-by-gers/3071015b-2e36-4da7-a180-ce5013f64b71.gltf bytes=19894 sha256=4e2779f934214f22cbf1d6d1cdc382d5a8fac1653ac389ec012339f7d609b364
