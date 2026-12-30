---
nrhp_ref: '78002320'
nrhp_refs_all:
- '78002320'
name: Palmer, John, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 4314 N. Mississippi Ave.
gers_id: 901a3b64-3b20-400a-9efd-6fd056043bc8
status: finished
publishable: true
held_reason: null
lon: -122.67516109333333
lat: 45.554925420000004
eave_height_m: 8.0
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002320.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002320.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002320
  review: pipeline/manual-review/78002320-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/78002320.py
model_file: models/oregon/multnomah/models-by-gers/901a3b64-3b20-400a-9efd-6fd056043bc8.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67516109333333
  lat: 45.554925420000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f0000005bbadd2637ab5ec0eb06657506c746409c1f35dc36ab5ec0a4b6c31506c746407fdb132436ab5ec07a37161406c746407fdb132436ab5ec098daf74d06c746403f96992d34ab5ec044dc9c4a06c746404bb7802b34ab5ec0d2ec702a08c7464057f20c7533ab5ec0a86dc32808c74640f8d2ca7333ab5ec0e32318bd09c74640f7a11c1634ab5ec078e3eebd09c74640c201881634ab5ec0661cd94b09c7464019e2581737ab5ec07859b85109c7464019e2581737ab5ec0a2aa532f09c74640ddac664238ab5ec0cc29013109c74640664b564538ab5ec0a945e97706c746405bbadd2637ab5ec0eb06657506c74640
  bbox:
  - -122.6753095
  - 45.554873
  - -122.6750154
  - 45.5549848
  index_anchor_offset_m: 2.44
---

# 78002320 — Palmer, John, House

4314 N. Mississippi Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `901a3b64-3b20-400a-9efd-6fd056043bc8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002320.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
