---
nrhp_ref: '85001336'
nrhp_refs_all:
- '85001336'
name: Graves-Fisher-Strong House
state: oregon
county: Polk
county_slug: polk
city: Monmouth
address: 391 E. Jackson St.
gers_id: c3b62fc5-55b6-4dee-acc2-982da48236b3
status: finished
publishable: true
held_reason: null
lon: -123.2320813909091
lat: 44.849370609090904
eave_height_m: 6.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001336.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001336.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001336
  review: pipeline/manual-review/85001336-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/85001336.py
model_file: models/oregon/polk/models-by-gers/c3b62fc5-55b6-4dee-acc2-982da48236b3.gltf
index: models/oregon/polk/index.yaml
anchor:
  lon: -123.2320813909091
  lat: 44.849370609090904
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000001ef3a6c7dbce5ec026964a2eb56c4640a3dd32f1d8ce5ec0d9caf044b56c4640a3f43b03d9ce5ec0d18547d1b96c46404af1f109d9ce5ec0d18547d1b96c4640c76efa0ed9ce5ec017ea5509bb6c46400d5d3fb3dace5ec0caf0e9fbba6c46405b3fa2aedace5ec0838cdbc3b96c4640a87d29f2dace5ec0c54d57c1b96c464025e428e5dace5ec067237c94b66c464066d01acddbce5ec02c67ef8cb66c46401ef3a6c7dbce5ec026964a2eb56c4640
  bbox:
  - -123.2321656
  - 44.8492792
  - -123.2319911
  - 44.8494579
  index_anchor_offset_m: 2.26
---

# 85001336 — Graves-Fisher-Strong House

391 E. Jackson St., Monmouth, Polk County, Oregon.

Status **finished**. GERS `c3b62fc5-55b6-4dee-acc2-982da48236b3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85001336.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
