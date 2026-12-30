---
nrhp_ref: '80003390'
nrhp_refs_all:
- '80003390'
name: Thompson, John L., House
state: oregon
county: Wasco
county_slug: wasco
city: The Dalles
address: 209 W. 3rd St.
gers_id: b25be67d-4480-46e2-bb43-eb16ef26c707
status: finished
publishable: true
held_reason: null
lon: -121.18628993749999
lat: 45.6026732375
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003390.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003390.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003390
  review: pipeline/manual-review/80003390-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003390.py
model_file: models/oregon/wasco/models-by-gers/b25be67d-4480-46e2-bb43-eb16ef26c707.gltf
index: models/oregon/wasco/index.yaml
anchor:
  lon: -121.18628993749999
  lat: 45.6026732375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000800000047109d54ea4b5ec0403ad09e26cd464052595e03ec4b5ec0ceee7f3628cd4640dfc5562bee4b5ec08868cfc023cd4640ec76ac08ed4b5ec0d6f1a9ad22cd4640aab5300bed4b5ec0f4dc425722cd464057ba7141ec4b5ec0306bbd3a22cd4640281fcc37ec4b5ec0d0ecbab722cd464047109d54ea4b5ec0403ad09e26cd4640
  bbox:
  - -121.1864117
  - 45.6026071
  - -121.1861774
  - 45.6027897
  index_anchor_offset_m: 2.68
---

# 80003390 — Thompson, John L., House

209 W. 3rd St., The Dalles, Wasco County, Oregon.

Status **finished**. GERS `b25be67d-4480-46e2-bb43-eb16ef26c707`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003390.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
