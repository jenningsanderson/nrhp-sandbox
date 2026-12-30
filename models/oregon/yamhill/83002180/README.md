---
nrhp_ref: '83002180'
nrhp_refs_all:
- '83002180'
name: Fenton, Frank W., House
state: oregon
county: Yamhill
county_slug: yamhill
city: McMinnville
address: 434 N. Evans St.
gers_id: 3ef20b2f-8587-4cc9-92bf-8af0423e0048
status: finished
publishable: true
held_reason: null
lon: -123.19416955
lat: 45.21124404
eave_height_m: 7.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002180.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002180.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002180
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 1
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.2/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/yamhill/models-by-gers/3ef20b2f-8587-4cc9-92bf-8af0423e0048.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.19416955
  lat: 45.21124404
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 0103000000010000000a0000005e352acb6bcc5ec0471163e30b9b4640b058c3456ecc5ec0d6cb4aee0b9b4640e5f857456ecc5ec0e30973710a9b4640151e34bb6ecc5ec04e4a9c700a9b46404abec8ba6ecc5ec03de5e2b9089b4640bc90b3556ecc5ec03de5e2b9089b4640f13048556ecc5ec04a230b3d079b4640941d763a6bcc5ec01a9f6e45079b4640a55a55406bcc5ec0719010e50b9b46405e352acb6bcc5ec0471163e30b9b4640
  bbox:
  - -123.1942585
  - 45.2111584
  - -123.1940447
  - 45.2113016
  index_anchor_offset_m: 2.55
---

# 83002180 — Fenton, Frank W., House

434 N. Evans St., McMinnville, Yamhill County, Oregon.

Status **finished**. GERS `3ef20b2f-8587-4cc9-92bf-8af0423e0048`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

footprint-mismatch

## Gaps

- Oversize vs ground plan labelled

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.2/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

County: Yamhill | 434 N. Evans St., McMinnville
Match: GERS 3ef20b2f-8587-4cc9-92bf-8af0423e0048 (previous 3ef20b2f-8587-4cc9-92bf-8af0423e0048) distanceM 2.4 areaM2 243.4 16.8x15.9m latest Overture 2026-12-16.0 +1km envelope
Rejection/reassignment/lobe: Current 3ef20b2f contains exact 434 NE Evans St + Yamhill County places, point 2.4m; 243m2 vs 134m2+veranda/bays stepped polygon articulates house mass Yamhill County Clerk 17e9e475 rejected named other

Evidence: 2.5st balloon frame 36x40ft low hip brackets chimneys dormers oriel/polygonal bay veranda
Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002180.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002180.pdf (cache conflation/oregon-clackamas-lane-yamhill/cache/83002180-*.pdf, text read, photos viewed; embedded-photo label where applicable)

### Iterations
- render1 bespoke re-sculpt from text/photos rooted in latest footprint/delineated lobe
- render2 same-agent critical judge fix (see script JUDGE r1 comment)

### Critical judge (same-agent, depth 2/2 — NOT independent review)
Scores /5 massingRoof/openingsBays/features/materials/footprintFit: (3.5, 3, 3.5, 3.5, 2.5) mean 3.2. Footprint-fit >=2.5 required to publish.

### Gaps
- Oversize vs ground plan labelled

Result: finished models/oregon/yamhill/models-by-gers/3ef20b2f-8587-4cc9-92bf-8af0423e0048.gltf bytes=35242 sha256=7605c90a487ac3d6cbbd0b406f56d8cfde41fab0f5fc8946d098a3bd2d0dfb97
