---
nrhp_ref: '75001596'
nrhp_refs_all:
- '75001596'
name: Marks, Morris, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1501 SW Harrison St.
gers_id: fb1833cd-ad36-481d-a4d8-7295283a0cb5
status: finished
publishable: true
held_reason: null
lon: -122.69195484
lat: 45.5137738
eave_height_m: 7.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001596.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001596.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001596
  review: pipeline/manual-review/75001596-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: full-height slant bays/portico narrowed (oversize glass
    slabs in render2), azimuth to street facade, total to chimney'
sculpt: sculpt.py
source_script: pipeline/manual/75001596.py
model_file: models/oregon/multnomah/models-by-gers/fb1833cd-ad36-481d-a4d8-7295283a0cb5.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69195484
  lat: 45.5137738
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000403b962d48ac5ec0df1ad82ac1c14640e7f5cc3747ac5ec024175234c5c146408db800344aac5ec0d0e4ac99c6c14640e5fdc9294bac5ec0f6285c8fc2c14640403b962d48ac5ec0df1ad82ac1c14640
  bbox:
  - -122.6920876
  - 45.5137075
  - -122.6918468
  - 45.5138733
  index_anchor_offset_m: 2.07
---

# 75001596 — Marks, Morris, House

1501 SW Harrison St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `fb1833cd-ad36-481d-a4d8-7295283a0cb5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/75001596.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: full-height slant bays/portico narrowed (oversize glass slabs in render2), azimuth to street facade, total to chimney
