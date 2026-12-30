---
nrhp_ref: '91000727'
nrhp_refs_all:
- '91000727'
name: Buck, Charles Amos, House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 211 Buck St.
gers_id: ed038770-27fa-4239-835f-e3c5b949a046
status: finished
publishable: true
held_reason: null
lon: -114.09495197777778
lat: 46.51074393333333
eave_height_m: 5.07
total_height_m: 6.02
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000727.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000727.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000727
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000727.py
model_file: models/montana/ravalli/models-by-gers/ed038770-27fa-4239-835f-e3c5b949a046.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09495197777778
  lat: 46.51074393333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000009000000090fe4ea11865cc04d0faf905e414740df3312a111865cc0939b97796141474049de944d14865cc0861bf0f9614147406753646314865cc0c8c8fe1e6141474019856e4015865cc0da33f04861414740078daa7015865cc0a62666625f414740f0ac383014865cc0c94400265f4147400d0bff3314865cc0761893fe5e414740090fe4ea11865cc04d0faf905e414740
  bbox:
  - -114.0950586
  - 46.5106984
  - -114.094826
  - 46.5108025
  index_anchor_offset_m: 0.93
---

# 91000727 — Buck, Charles Amos, House

211 Buck St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `ed038770-27fa-4239-835f-e3c5b949a046`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000727.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, Craftsman style residence of wood frame construction
- plan is symmetrical and T-shaped with intersecting, moderately pitched, gabled roofs
- eaves project, and are decorated with single brackets
- multi-light decorative, diamond-pattern sash in the upper window
- porch spans the entire front of the house
- supported by compound posts in four groupings symmetrically spaced

## Gaps

- TEXT-VS-PHOTO: text intersecting gables, photo p.1 continuous front slope with hip-like ends; modeled hip main roof ridge N-S over porch + intersecting rear gable as photographed.
- Heights photo proportion eave 3.40m ridge 5.45m chimneys 6.02m; Overture ML 5.07m ~ridge, placeholder total 8.88m inflated.
- Outbuildings (ice house p.5, barn, packing house, warehouse) not modeled; SW 1931 addition not distinguished as separate mass; side/rear fenestration partly inferred. Provisional low match but T footprint matches text/photo.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
