---
nrhp_ref: '83002170'
nrhp_refs_all:
- '83002170'
name: Berg, Charles F., Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 615 SW Broadway
gers_id: a3bc7b09-3b12-488c-9640-92bbab8d1627
status: finished
publishable: true
held_reason: null
lon: -122.67972036
lat: 45.5198142
eave_height_m: 15.6
total_height_m: 16.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002170.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002170.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002170
  review: pipeline/manual-review/83002170-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/83002170.py
model_file: models/oregon/multnomah/models-by-gers/a3bc7b09-3b12-488c-9640-92bbab8d1627.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67972036
  lat: 45.5198142
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000004e16ad927eab5ec0f7f9394f86c24640ef86d9707dab5ec0a15f00868ac2464099428c7c83ab5ec0e7470db78dc24640f8d15f9e84ab5ec03de2468089c246404e16ad927eab5ec0f7f9394f86c24640
  bbox:
  - -122.6799694
  - 45.5197238
  - -122.6795313
  - 45.5199498
  index_anchor_offset_m: 3.43
---

# 83002170 — Berg, Charles F., Building

615 SW Broadway, Portland, Multnomah County, Oregon.

Status **finished**. GERS `a3bc7b09-3b12-488c-9640-92bbab8d1627`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002170.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Peacock/sunburst spandrel motifs simplified to cream bands + gold zigzag parapet; party-wall sides given sparse windows (undocumented elevations labelled)
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer
