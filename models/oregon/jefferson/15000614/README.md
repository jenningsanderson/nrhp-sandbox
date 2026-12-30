---
nrhp_ref: '15000614'
nrhp_refs_all:
- '15000614'
name: Jefferson County Courthouse
state: oregon
county: Jefferson
county_slug: jefferson
city: Madras
address: 34 SE. D St.
gers_id: 845b3c4d-ca69-4c32-b281-7c1027eee106
status: finished
publishable: true
held_reason: null
lon: -121.12888754000001
lat: 44.63378794
eave_height_m: 8.85
total_height_m: 9.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000614.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000614.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000614
  review: pipeline/manual-review/15000614-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/15000614.py
model_file: models/oregon/jefferson/models-by-gers/845b3c4d-ca69-4c32-b281-7c1027eee106.gltf
index: models/oregon/jefferson/index.yaml
anchor:
  lon: -121.12888754000001
  lat: 44.63378794
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000cd53c2b840485ec0896e073422514640cd53c2b840485ec0f1796a9a1c514640343cac263e485ec0f1796a9a1c514640343cac263e485ec0896e073422514640cd53c2b840485ec0896e073422514640
  bbox:
  - -121.1289503
  - 44.6336854
  - -121.1287934
  - 44.6338563
  index_anchor_offset_m: 2.27
---

# 15000614 — Jefferson County Courthouse

34 SE. D St., Madras, Jefferson County, Oregon.

Status **finished**. GERS `845b3c4d-ca69-4c32-b281-7c1027eee106`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/15000614.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Jailhouse omitted (outside footprint, labelled); sign lettering not modeled; diamond glazing simplified to transom panels
- Height estimated from 2 stories+raised basement+parapet in photos; Overture 6.65m contradicted

## Judge / review summary

independentReview: recorded (separate agent)
