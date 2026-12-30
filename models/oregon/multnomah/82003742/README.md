---
nrhp_ref: '82003742'
nrhp_refs_all:
- '82003742'
name: Burke-Clark House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2610 NW Cornell Rd.
gers_id: 5b26d15d-5c9f-4cea-9599-3ec389e83b8f
status: finished
publishable: true
held_reason: null
lon: -122.70506956190476
lat: 45.52970377142857
eave_height_m: 4.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003742.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003742.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003742
  review: pipeline/manual-review/82003742-REVIEW.md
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
source_script: pipeline/manual/82003742.py
model_file: models/oregon/multnomah/models-by-gers/5b26d15d-5c9f-4cea-9599-3ec389e83b8f.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70506956190476
  lat: 45.52970377142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 010300000001000000150000004ad3a0681ead5ec09180d1e5cdc3464079573d601ead5ec06c00db66cfc346401a4f04711ead5ec03caa5093cfc34640f011d66b1fad5ec0ef0c09cecfc34640c059efdc20ad5ec0a8ea7992cfc34640cb7ad6da20ad5ec02be33a21cfc34640cbd6fa2221ad5ec06ca4b61ecfc346405475ea2521ad5ec02b9b83b1cfc3464083948e2823ad5ec0a8ea7992cfc346406b3bb71a23ad5ec09d4830d5ccc34640e9a7ee8021ad5ec0cdfadef0ccc346406c41ef8d21ad5ec0395be5aecac346400d56f72320ad5ec01b1428bdcac3464090d8ee1e20ad5ec0e0151cb9c9c346402cd1feac1ead5ec0c2ce5ec7c9c34640a94e07b21ead5ec0fdcc6acbcac34640bb18b95d1ead5ec0276085a5cbc346406d3656621ead5ec03ee4d29dccc346407912222a1ead5ec08bdd3eabccc346404a777c201ead5ec04fbf55e8cdc346404ad3a0681ead5ec09180d1e5cdc34640
  bbox:
  - -122.7052709
  - 45.5295936
  - -122.7049638
  - 45.5297792
  index_anchor_offset_m: 1.97
---

# 82003742 — Burke-Clark House

2610 NW Cornell Rd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `5b26d15d-5c9f-4cea-9599-3ec389e83b8f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003742.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
