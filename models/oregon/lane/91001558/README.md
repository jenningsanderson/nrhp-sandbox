---
nrhp_ref: '91001558'
nrhp_refs_all:
- '91001558'
name: Cochran--Rice Farm Complex
state: oregon
county: Lane
county_slug: lane
city: Cottage Grove
address: 993 N. Lane St.
gers_id: 24cc7692-cef7-4584-b7bf-b1e4d56cd1b2
status: finished
publishable: true
held_reason: null
lon: -123.05316308181818
lat: 43.80492421818182
eave_height_m: 3.9
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001558.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001558.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001558
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 1
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.1/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/lane/models-by-gers/24cc7692-cef7-4584-b7bf-b1e4d56cd1b2.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.05316308181818
  lat: 43.80492421818182
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 0103000000010000000b000000d2f1e20e65c35ec06179461108e74540a7c585a867c35ec06c35351a0ae745402ad2b30f68c35ec04f7ee60709e745405fe5756968c35ec0255b5d4e09e74540cac6dee668c35ec02cc2a8ff07e745404dd6a88768c35ec002e7d6b507e74540187b2fbe68c35ec06d6fb72407e74540496760e465c35ec080cc73e904e7454008ee9b5665c35ec02090f06206e74540490b3c9c65c35ec0eb34779906e74540d2f1e20e65c35ec06179461108e74540
  bbox:
  - -123.0532777
  - 43.8048374
  - -123.0530431
  - 43.8049958
  index_anchor_offset_m: 0.74
---

# 91001558 — Cochran--Rice Farm Complex

993 N. Lane St., Cottage Grove, Lane County, Oregon.

Status **finished**. GERS `24cc7692-cef7-4584-b7bf-b1e4d56cd1b2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

footprint-oversize

## Gaps

- Oversize vs house plan labelled; complex barn/shed not modelled (main house only)

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.1/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

County: Lane | 993 N. Lane St., Cottage Grove
Match: GERS 24cc7692-cef7-4584-b7bf-b1e4d56cd1b2 (previous 24cc7692-cef7-4584-b7bf-b1e4d56cd1b2) distanceM 41.5 areaM2 183.0 18.9x17.6m latest Overture 2026-12-16.0 +1km envelope
Rejection/reassignment/lobe: Current 24cc7692 contains exact 993 N Lane St, 183m2 vs 128m2 house+porches ~150m2, stepped polygon articulates house+porch mass 7d0130d3 74.7m2 exact-address-near rejected too small/outbuilding; mini-storage rejected

Evidence: 1.5st Bungalow house 30x46ft wood shingle pavilion hip/gable projecting porches raised foundation; barn/shed/garage separate
Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001558.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001558.pdf (cache conflation/oregon-clackamas-lane-yamhill/cache/91001558-*.pdf, text read, photos viewed; embedded-photo label where applicable)

### Iterations
- render1 bespoke re-sculpt from text/photos rooted in latest footprint/delineated lobe
- render2 same-agent critical judge fix (see script JUDGE r1 comment)

### Critical judge (same-agent, depth 2/2 — NOT independent review)
Scores /5 massingRoof/openingsBays/features/materials/footprintFit: (3.5, 3, 3, 3.5, 2.5) mean 3.1. Footprint-fit >=2.5 required to publish.

### Gaps
- Oversize vs house plan labelled; complex barn/shed not modelled (main house only)

Result: finished models/oregon/lane/models-by-gers/24cc7692-cef7-4584-b7bf-b1e4d56cd1b2.gltf bytes=28748 sha256=33c5e9711a5e4effff54aa6bcf6bb9bd86b92980ae9d3b35c8c1ff6f990951cf
