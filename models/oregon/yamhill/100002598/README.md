---
nrhp_ref: '100002598'
nrhp_refs_all:
- '100002598'
name: Wennerberg, John B., Barn
state: oregon
county: Yamhill
county_slug: yamhill
city: Carlton
address: 501 S Park St.
gers_id: e9de7ae2-7cde-48f4-af5f-996bfaa2c59b
status: finished
publishable: true
held_reason: null
lon: -123.17828377777778
lat: 45.290991999999996
eave_height_m: 5.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002598.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002598.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002598
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 1
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.3/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/yamhill/models-by-gers/e9de7ae2-7cde-48f4-af5f-996bfaa2c59b.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.17828377777778
  lat: 45.290991999999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 0103000000010000000900000047e5266a69cb5ec0166bb8c83da546402fa3586e69cb5ec05e4bc8073da54640f03504c765cb5ec0bd5301f73ca5464037fc6eba65cb5ec0435376fa41a546408fab915d69cb5ec0e44a3d0b42a546407769c36169cb5ec0f7e978cc40a54640f33cb83b6bcb5ec0c765dcd440a54640c3b81b446bcb5ec0e6e61bd13da5464047e5266a69cb5ec0166bb8c83da54640
  bbox:
  - -123.178422
  - 45.290923
  - -123.178084
  - 45.291078
  index_anchor_offset_m: 3.83
---

# 100002598 — Wennerberg, John B., Barn

501 S Park St., Carlton, Yamhill County, Oregon.

Status **finished**. GERS `e9de7ae2-7cde-48f4-af5f-996bfaa2c59b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- West strip not modelled; shared polygon split needed

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.3/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

County: Yamhill | 501 S Park St., Carlton
Match: GERS e9de7ae2-7cde-48f4-af5f-996bfaa2c59b (previous e9de7ae2-7cde-48f4-af5f-996bfaa2c59b) distanceM 0.0 areaM2 387.0 26.5x17.3m latest Overture 2026-12-16.0 +1km envelope
Rejection/reassignment/lobe: Current e9de7ae2 point inside; main east block 17.4x17.1m delineated vs 16.5x15.8m barn, west strip rejected former outbuilding/breezeway merged mass 540357db 503 S Park rejected neighbouring house

Evidence: Barn c1895 54x52ft steep metal gable red drop siding fieldstone foundation sliding/hayloft doors (embedded photos)
Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002598.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002598.pdf (cache conflation/oregon-clackamas-lane-yamhill/cache/100002598-*.pdf, text read, photos viewed; embedded-photo label where applicable)

### Iterations
- render1 bespoke re-sculpt from text/photos rooted in latest footprint/delineated lobe
- render2 same-agent critical judge fix (see script JUDGE r1 comment)

### Critical judge (same-agent, depth 2/2 — NOT independent review)
Scores /5 massingRoof/openingsBays/features/materials/footprintFit: (3.5, 3, 3.5, 3.5, 3) mean 3.3. Footprint-fit >=2.5 required to publish.

### Gaps
- West strip not modelled; shared polygon split needed

Result: finished models/oregon/yamhill/models-by-gers/e9de7ae2-7cde-48f4-af5f-996bfaa2c59b.gltf bytes=18026 sha256=b1a6e5a5bc519e2d61ebf74114c69e1a03ab660ea8f7c8a6598f422e736ef4fd
