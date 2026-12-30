---
nrhp_ref: '91000802'
nrhp_refs_all:
- '91000802'
name: Crook County Bank Building
state: oregon
county: Crook
county_slug: crook
city: Prineville
address: 246 N. Main St.
gers_id: c3529d9a-f3af-4c36-b312-8d49f914c155
status: finished
publishable: true
held_reason: null
lon: -120.8468263
lat: 44.302784859999996
eave_height_m: 8
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000802.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000802.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000802
  review: pipeline/manual-review/91000802-REVIEW.md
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
source_script: pipeline/manual/91000802.py
model_file: models/oregon/crook/models-by-gers/c3529d9a-f3af-4c36-b312-8d49f914c155.gltf
index: models/oregon/crook/index.yaml
anchor:
  lon: -120.8468263
  lat: 44.302784859999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000ff8469ce30365ec061c5a9d6c22646404a86d2cd34365ec0e447a1d1c226464062c8a0c934365ec062ff2be1bf264640ff8469ce30365ec04abd5de5bf264640ff8469ce30365ec061c5a9d6c2264640
  bbox:
  - -120.8469729
  - 44.3027307
  - -120.8467289
  - 44.302821
  index_anchor_offset_m: 2.19
---

# 91000802 — Crook County Bank Building

246 N. Main St., Prineville, Crook County, Oregon.

Status **finished**. GERS `c3529d9a-f3af-4c36-b312-8d49f914c155`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000802.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)
