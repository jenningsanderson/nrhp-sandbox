---
nrhp_ref: '84000121'
nrhp_refs_all:
- '84000121'
name: Holmes, Gustavus, House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 682 34th St.
gers_id: 9d042ae5-dce8-49e0-9b3e-2052370b2b4a
status: finished
publishable: true
held_reason: null
lon: -123.80547836363635
lat: 46.19069953636364
eave_height_m: 7.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000121.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000121.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000121
  review: pipeline/manual-review/84000121-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/84000121.py
model_file: models/oregon/clatsop/models-by-gers/9d042ae5-dce8-49e0-9b3e-2052370b2b4a.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.80547836363635
  lat: 46.19069953636364
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000dbf813958df35ec0b2dd98f969184740d563b6bf8ef35ec0dc5c46fb69184740286211c38ef35ec0494dbb9866184740be2abc708cf35ec0608f899466184740be2abc708cf35ec042a4f0ea66184740bfba2a508bf35ec084656ce866184740007ca64d8bf35ec00b57ac8669184740d05092648cf35ec035d6598869184740713150638cf35ec08e4935a26a18474046393d948df35ec0b8c8e2a36a184740dbf813958df35ec0b2dd98f969184740
  bbox:
  - -123.8055885
  - 46.1906305
  - -123.8053774
  - 46.1907544
  index_anchor_offset_m: 2.12
---

# 84000121 — Holmes, Gustavus, House

682 34th St., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `9d042ae5-dce8-49e0-9b3e-2052370b2b4a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84000121.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Tower angle approximated axis-aligned corner
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
