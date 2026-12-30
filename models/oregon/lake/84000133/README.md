---
nrhp_ref: '84000133'
nrhp_refs_all:
- '84000133'
name: Bailey and Massingill Store
state: oregon
county: Lake
county_slug: lake
city: Lakeview
address: 4 N. E St.
gers_id: df937006-4d14-4716-b78f-198c93fefc40
status: finished
publishable: true
held_reason: null
lon: -120.3445606
lat: 42.18966062
eave_height_m: 5.55
total_height_m: 8.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000133.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000133.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000133
  review: pipeline/manual-review/84000133-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: publishable. | Verdict: publishable, held=false preserved
    (no demotion). independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/84000133.py
model_file: models/oregon/lake/models-by-gers/df937006-4d14-4716-b78f-198c93fefc40.gltf
index: models/oregon/lake/index.yaml
anchor:
  lon: -120.3445606
  lat: 42.18966062
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000efb490db0a165ec058d9887148184540d42cd0ee10165ec07620466348184540210f33ea10165ec0b3a6c3544418454006f75ed70a165ec02a1fdd6344184540efb490db0a165ec058d9887148184540
  bbox:
  - -120.3447835
  - 42.1895853
  - -120.3444117
  - 42.1897108
  index_anchor_offset_m: 3.35
---

# 84000133 — Bailey and Massingill Store

4 N. E St., Lakeview, Lake County, Oregon.

Status **finished**. GERS `df937006-4d14-4716-b78f-198c93fefc40`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84000133.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- North wall material not stated - embossed metal continued, labelled; sign lettering not modelled (no photo textures); crest/finials restored in form though missing at nomination

## Judge / review summary

Review verdicts: Verdict: publishable. | Verdict: publishable, held=false preserved (no demotion). independentReview: recorded (separate agent)
