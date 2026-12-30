---
nrhp_ref: '92001377'
nrhp_refs_all:
- '92001377'
name: Oriental Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3562 SE. Harrison St.
gers_id: ff294427-9176-4d3e-9384-3b6f29a590c4
status: finished
publishable: true
held_reason: null
lon: -122.62717686
lat: 45.50861514
eave_height_m: 7
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001377.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001377.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001377
  review: pipeline/manual-review/92001377-REVIEW.md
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
source_script: pipeline/manual/92001377.py
model_file: models/oregon/multnomah/models-by-gers/ff294427-9176-4d3e-9384-3b6f29a590c4.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.62717686
  lat: 45.50861514
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000009667148120a85ec0943b229518c1464078094e7d20a85ec07a5d75d31cc14640e575696828a85ec0c856e1e01cc1464003d42f6c28a85ec0e2348ea218c146409667148120a85ec0943b229518c14640
  bbox:
  - -122.6274672
  - 45.5085627
  - -122.626983
  - 45.5086938
  index_anchor_offset_m: 4.03
---

# 92001377 — Oriental Apartments

3562 SE. Harrison St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `ff294427-9176-4d3e-9384-3b6f29a590c4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001377.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)
