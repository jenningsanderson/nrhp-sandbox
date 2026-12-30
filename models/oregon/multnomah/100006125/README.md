---
nrhp_ref: '100006125'
nrhp_refs_all:
- '100006125'
name: Patton Home
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 4619 North Michigan Ave.
gers_id: f569621c-3d49-418b-83b9-0cd6f8af551f
status: finished
publishable: true
held_reason: null
lon: -122.67753390869565
lat: 45.55641705652174
eave_height_m: 8.6
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006125.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006125.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006125
  review: pipeline/manual-review/100006125-REVIEW.md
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
source_script: pipeline/manual/100006125.py
model_file: models/oregon/multnomah/models-by-gers/f569621c-3d49-418b-83b9-0cd6f8af551f.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67753390869565
  lat: 45.55641705652174
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001700000001f73c7f5aab5ec0c3a0a75c3cc7464078584d7c5aab5ec069215c5c3ec7464083fa96395dab5ec0a5dde8633ec74640e219d93a5dab5ec0f8c7d68e3dc746409824856863ab5ec099bf9d9f3dc7464015a28d6d63ab5ec00c2bcbc639c746403618343e5dab5ec06b3304b639c746403618343e5dab5ec002ff4a9d36c7464020da7d7d63ab5ec01a41199936c7464020da7d7d63ab5ec0c868d3c732c74640fa168c005dab5ec028710cb732c74640d097defe5cab5ec03f7f901b34c74640782403e55bab5ec0eb80351834c74640d74345e65bab5ec087d569ee32c74640202a8d9859ab5ec0e0d8b3e732c746406d0cf09359ab5ec07ff21c3636c7464090df36ae5aab5ec03e31a13836c7464013622ea95aab5ec030a589d239c7464002840f255aab5ec0246d99c239c746406dc438245aab5ec09a8356163bc74640dead2cd159ab5ec0d03af4273bc74640b42e7fcf59ab5ec09a21fa5a3cc7464001f73c7f5aab5ec0c3a0a75c3cc74640
  bbox:
  - -122.6779474
  - 45.5562352
  - -122.6773424
  - 45.5565915
  index_anchor_offset_m: 4.0
---

# 100006125 — Patton Home

4619 North Michigan Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `f569621c-3d49-418b-83b9-0cd6f8af551f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100006125.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
