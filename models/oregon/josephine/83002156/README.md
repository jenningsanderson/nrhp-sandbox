---
nrhp_ref: '83002156'
nrhp_refs_all:
- '83002156'
name: Smith, Herbert and Katherine, House
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 139 SW I St.
gers_id: 8cd0deca-60fa-4964-8fcd-faa4918d3e28
status: finished
publishable: true
held_reason: null
lon: -123.32904174000001
lat: 42.437679700000004
eave_height_m: 5.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002156.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002156.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002156
  review: pipeline/manual-review/83002156-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/83002156.py
model_file: models/oregon/josephine/models-by-gers/8cd0deca-60fa-4964-8fcd-faa4918d3e28.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.32904174000001
  lat: 42.437679700000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000826b932f0dd55ec0806a172e063845402d301ae810d55ec061037d7d08384540aac18fc511d55ec0d987067305384540349d9d0c0ed55ec08dae772403384540826b932f0dd55ec0806a172e06384540
  bbox:
  - -123.3292097
  - 42.4375959
  - -123.3289298
  - 42.4377591
  index_anchor_offset_m: 2.31
---

# 83002156 — Smith, Herbert and Katherine, House

139 SW I St., Grants Pass, Josephine County, Oregon.

Status **finished**. GERS `8cd0deca-60fa-4964-8fcd-faa4918d3e28`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002156.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Cross gables as dormers
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
