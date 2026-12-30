---
nrhp_ref: '90000843'
nrhp_refs_all:
- '90000843'
name: Astoria Elks Building
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 453 Eleventh St.
gers_id: c79d1a05-319d-43e5-8984-d8af3637b4a6
status: finished
publishable: true
held_reason: null
lon: -123.83211227142858
lat: 46.18791137142858
eave_height_m: 13.5
total_height_m: 14.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000843.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000843.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000843
  review: pipeline/manual-review/90000843-REVIEW.md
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
source_script: pipeline/manual/90000843.py
model_file: models/oregon/clatsop/models-by-gers/c79d1a05-319d-43e5-8984-d8af3637b4a6.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.83211227142858
  lat: 46.18791137142858
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000045a79d503ef55ec073e4373b0818474022ffcc203ef55ec009e1d1c6111847405ce0979f40f55ec0e59425df1118474066097c8f44f55ec0fd0406ff111847402a64f89944f55ec063601dc70f1847405411b8bf44f55ec079454b790818474045a79d503ef55ec073e4373b08184740
  bbox:
  - -123.8323211
  - 46.1877512
  - -123.831917
  - 46.1880492
  index_anchor_offset_m: 4.6
---

# 90000843 — Astoria Elks Building

453 Eleventh St., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `c79d1a05-319d-43e5-8984-d8af3637b4a6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000843.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
