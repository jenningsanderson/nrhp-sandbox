---
nrhp_ref: '90001514'
nrhp_refs_all:
- '90001514'
name: Hickey, James, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 6719 SE 29th Ave.
gers_id: e3037bc6-5d36-4b07-a8f9-5a38fae119fd
status: finished
publishable: true
held_reason: null
lon: -122.6337184
lat: 45.47430017777778
eave_height_m: 6.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001514.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001514.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001514
  review: pipeline/manual-review/90001514-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read
    from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90001514.py
model_file: models/oregon/multnomah/models-by-gers/e3037bc6-5d36-4b07-a8f9-5a38fae119fd.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6337184
  lat: 45.47430017777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000f808ebb58fa85ec09e2e41fcb2bc464058b89b968ea85ec075af93fab2bc4640c3f8c4958ea85ec09899e326b4bc4640ac5d6e8b8da85ec0d95a5f24b4bc4640c39f3c878da85ec04241295ab9bc4640fe55911b8fa85ec00080ad5cb9bc46409315681c8fa85ec0b977c36cb8bc4640104bb9b18fa85ec0e3f6706eb8bc4640f808ebb58fa85ec09e2e41fcb2bc4640
  bbox:
  - -122.6337714
  - 45.474212
  - -122.6336382
  - 45.4744068
  index_anchor_offset_m: 1.77
---

# 90001514 — Hickey, James, House

6719 SE 29th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `e3037bc6-5d36-4b07-a8f9-5a38fae119fd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001514.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)
