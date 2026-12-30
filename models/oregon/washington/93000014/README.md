---
nrhp_ref: '93000014'
nrhp_refs_all:
- '93000014'
name: Shaver--Bilyeu House
state: oregon
county: Washington
county_slug: washington
city: Tigard
address: 16445 SW. 92nd Ave.
gers_id: 7f835ad3-cf34-4070-96c7-83e5a327936c
status: finished
publishable: true
held_reason: null
lon: -122.77201742857143
lat: 45.40091628571429
eave_height_m: 4.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000014.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000014.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000014
  review: pipeline/manual-review/93000014-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93000014.py
model_file: models/oregon/washington/models-by-gers/7f835ad3-cf34-4070-96c7-83e5a327936c.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.77201742857143
  lat: 45.40091628571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000035351a0a69b15ec0c0a5ad5b4eb346405a2bda1c67b15ec0fa6f6fc850b3464060a05a3368b15ec05fa5715e52b34640b93077d267b15ec0ac2814d852b34640350708e668b15ec087a81d5954b34640f3f79c056bb15ec0a152808351b3464035351a0a69b15ec0c0a5ad5b4eb34640
  bbox:
  - -122.7721571
  - 45.4008288
  - -122.7719185
  - 45.4010116
  index_anchor_offset_m: 1.66
---

# 93000014 — Shaver--Bilyeu House

16445 SW. 92nd Ave., Tigard, Washington County, Oregon.

Status **finished**. GERS `7f835ad3-cf34-4070-96c7-83e5a327936c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000014.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
