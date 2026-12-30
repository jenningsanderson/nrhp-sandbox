---
nrhp_ref: '78002288'
nrhp_refs_all:
- '78002288'
name: IOOF Building
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 49--57 N. Main St.
gers_id: 3599f036-7d49-47fc-9366-5c75b0c85c54
status: finished
publishable: true
held_reason: null
lon: -122.71586895714286
lat: 42.19772295714286
eave_height_m: 9
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002288.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002288.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002288
  review: pipeline/manual-review/78002288-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/78002288.py
model_file: models/oregon/jackson/models-by-gers/3599f036-7d49-47fc-9366-5c75b0c85c54.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71586895714286
  lat: 42.19772295714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000f645425bcead5ec02c62d8614c194540904f2388cead5ec041029024521945407dec2e50d2ad5ec01222cfe4511945409a33ec41d2ad5ec042507f0750194540533cd3f0d2ad5ec01fd6c0fb4f194540654ba0d2d2ad5ec0d90759164c194540f645425bcead5ec02c62d8614c194540
  bbox:
  - -122.7159998
  - 42.1976345
  - -122.71572
  - 42.1978193
  index_anchor_offset_m: 2.8
---

# 78002288 — IOOF Building

49--57 N. Main St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `3599f036-7d49-47fc-9366-5c75b0c85c54`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002288.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)
