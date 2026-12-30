---
nrhp_ref: '81000496'
nrhp_refs_all:
- '81000496'
name: Benson, Judge Henry L., House
state: oregon
county: Klamath
county_slug: klamath
city: Klamath Falls
address: 137 High St.
gers_id: 34afd02a-e515-44ed-a878-daec012b89dc
status: finished
publishable: true
held_reason: null
lon: -121.78769609999999
lat: 42.223037
eave_height_m: 7
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000496.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000496.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000496
  review: pipeline/manual-review/81000496-REVIEW.md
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
source_script: pipeline/manual/81000496.py
model_file: models/oregon/klamath/models-by-gers/34afd02a-e515-44ed-a878-daec012b89dc.gltf
index: models/oregon/klamath/index.yaml
anchor:
  lon: -121.78769609999999
  lat: 42.223037
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d5def1376b725ec02f70d4658c1c454048bab07f68725ec072c7f6b5891c4540a21f573467725ec0115729988c1c45402f4498ec69725ec0cfff06488f1c4540d5def1376b725ec02f70d4658c1c4540
  bbox:
  - -121.7877941
  - 42.2229526
  - -121.7875491
  - 42.2231226
  index_anchor_offset_m: 2.02
---

# 81000496 — Benson, Judge Henry L., House

137 High St., Klamath Falls, Klamath County, Oregon.

Status **finished**. GERS `34afd02a-e515-44ed-a878-daec012b89dc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000496.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)
