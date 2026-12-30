---
nrhp_ref: '77001113'
nrhp_refs_all:
- '77001113'
name: Poulsen, Johan, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3040 SE McLoughlin Blvd.
gers_id: 27f430fc-d778-47f6-9501-53a4134a3695
status: finished
publishable: true
held_reason: null
lon: -122.66007183333333
lat: 45.500983152380954
eave_height_m: 8.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001113.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001113.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001113
  review: pipeline/manual-review/77001113-REVIEW.md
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
source_script: pipeline/manual/77001113.py
model_file: models/oregon/multnomah/models-by-gers/27f430fc-d778-47f6-9501-53a4134a3695.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66007183333333
  lat: 45.500983152380954
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000015000000d4ba0d6a3faa5ec08489f5fc1fc04640d4ba0d6a3faa5ec073243c461ec046403f8ba5483eaa5ec0df6465451ec046403f8ba5483eaa5ec032079c001ec04640d508fd4c3daa5ec09d47c5ff1dc04640d508fd4c3daa5ec05ce26d4a1ec046401155f8333caa5ec0c72297491ec046401155f8333caa5ec019b95d1e21c04640f8c43a553eaa5ec0ae78341f21c0464099bc01663eaa5ec07e22aa4b21c046400a302c7f3eaa5ec0b90c497721c0464004594fad3eaa5ec0cb773aa121c04640fe8172db3eaa5ec0e9ec09b721c04640c826f9113faa5ec0a72b8eb921c046406347e3503faa5ec07879df9d21c04640452e38833faa5ec03057506221c04640861dc6a43faa5ec0077c7e1821c04640569929ad3faa5ec04ee6c4c320c046409e5f94a03faa5ec08a181b5f20c046402dec69873faa5ec084b7072120c04640d4ba0d6a3faa5ec08489f5fc1fc04640
  bbox:
  - -122.6601365
  - 45.5009155
  - -122.6599245
  - 45.5010292
  index_anchor_offset_m: 5.29
---

# 77001113 — Poulsen, Johan, House

3040 SE McLoughlin Blvd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `27f430fc-d778-47f6-9501-53a4134a3695`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77001113.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
