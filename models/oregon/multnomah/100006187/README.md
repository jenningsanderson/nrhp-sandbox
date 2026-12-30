---
nrhp_ref: '100006187'
nrhp_refs_all:
- '100006187'
name: Mallory Avenue Christian Church
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 126 NE Alberta St.
gers_id: 8e32cf38-bbe4-4891-bee9-f7236f236301
status: finished
publishable: true
held_reason: null
lon: -122.66386874545455
lat: 45.5589445
eave_height_m: 9.2
total_height_m: 16.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006187.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006187.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006187
  review: pipeline/manual-review/100006187-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: **PUBLISHABLE (substitute text)** (held=false) | Verdict:
    **PUBLISHABLE_SUBSTITUTE_TEXT** (held=false) independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100006187.py
model_file: models/oregon/multnomah/models-by-gers/8e32cf38-bbe4-4891-bee9-f7236f236301.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66386874545455
  lat: 45.5589445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000004a7f8a3e7aaa5ec071a719f78bc7464056a0713c7aaa5ec08d5830968ec74640cc4065fc7baa5ec04c97b4988ec74640cc4065fc7baa5ec028c1d1448ec74640ace7ffb080aa5ec0647d5e4c8ec746406b2684b380aa5ec0002082058bc74640fafa100a80aa5ec0d7a0d4038bc74640ad18ae0e80aa5ec098af816385c74640152411757aaa5ec0c8331e5b85c7464098a608707aaa5ec071a719f78bc746404a7f8a3e7aaa5ec071a719f78bc74640
  bbox:
  - -122.6641053
  - 45.5587572
  - -122.6637107
  - 45.5590392
  index_anchor_offset_m: 11.28
---

# 100006187 — Mallory Avenue Christian Church

126 NE Alberta St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `8e32cf38-bbe4-4891-bee9-f7236f236301`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100006187.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Nomination photos NOT viewed (cache not digitized) - proportions from text + footprint + Overture height only; roof intersections simplified; solar panels/blade sign omitted
- Render1: SE view hid north sanctuary gable/tower entry and main roof swamped east cross-gable; render2 NE azimuth, main gable narrowed
- Independent review: Photos not viewed; roof intersections/hyphen flat roofs simplified; solar panels/blade sign omitted; spire height estimated.

## Judge / review summary

Review verdicts: Verdict: **PUBLISHABLE (substitute text)** (held=false) | Verdict: **PUBLISHABLE_SUBSTITUTE_TEXT** (held=false) independentReview: recorded (separate agent)
