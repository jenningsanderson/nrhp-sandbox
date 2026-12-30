---
nrhp_ref: '86001236'
nrhp_refs_all:
- '86001236'
name: Bartlett, Robert Rensselaer, House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 1215 Fifteenth St.
gers_id: 0c8702e3-cd15-48c6-8a53-9831307c0271
status: finished
publishable: true
held_reason: null
lon: -123.8268022
lat: 46.1829048
eave_height_m: 4.0
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001236.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001236.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001236
  review: pipeline/manual-review/86001236-REVIEW.md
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
source_script: pipeline/manual/86001236.py
model_file: models/oregon/clatsop/models-by-gers/0c8702e3-cd15-48c6-8a53-9831307c0271.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.8268022
  lat: 46.1829048
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000046240a2debf45ec01953550d67174740350708e6e8f45ec08ac67f26671747405fb4c70be9f45ec069ddabfb6c174740588ffb56ebf45ec0f86981e26c17474046240a2debf45ec01953550d67174740
  bbox:
  - -123.826864
  - 46.1828324
  - -123.826715
  - 46.1830134
  index_anchor_offset_m: 2.23
---

# 86001236 — Bartlett, Robert Rensselaer, House

1215 Fifteenth St., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `0c8702e3-cd15-48c6-8a53-9831307c0271`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86001236.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
