---
nrhp_ref: '94000870'
nrhp_refs_all:
- '94000870'
name: Anderson Style Shop
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 222 Main St.
gers_id: ea515664-9221-4c43-b65e-66ca5caaa748
status: finished
publishable: true
held_reason: null
lon: -114.31335962
lat: 48.19629268
eave_height_m: 7.1
total_height_m: 7.78
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000870.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000870.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000870
  review: pipeline/manual-review/94000870-REVIEW.md
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: Independent review recorded in judge_summary but no verdict or rubric scores; sculpting
    package verdict UNJUDGED (no JUDGE.md). Status field is separate.
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/94000870.py
model_file: models/montana/flathead/models-by-gers/ea515664-9221-4c43-b65e-66ca5caaa748.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31335962
  lat: 48.19629268
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000ad97f0950a945cc07731282e22194840c0875cba13945cc06d33ba281f19484067fadb5413945cc0f103a1061d194840540a70300a945cc0fc010f0c20194840ad97f0950a945cc07731282e22194840
  bbox:
  - -114.3137041
  - 48.1961983
  - -114.3131219
  - 48.1963556
  index_anchor_offset_m: 26.05
---

# 94000870 — Anderson Style Shop

222 Main St., Kalispell, Flathead County, Montana.

Status **finished**. GERS `ea515664-9221-4c43-b65e-66ca5caaa748`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000870.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Art Nouveau paneling/lighting detail simplified to sign band + stepped parapet
- 42.6m depth taken as Overture truth; interior apartment not modeled

## Judge / review summary

independentReview: recorded (separate agent)
