---
nrhp_ref: '85001408'
nrhp_refs_all:
- '85001408'
name: Huntoon Residence
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 722 W. Water
gers_id: 0caf3567-4805-4f16-8cf2-984ee44a0949
status: finished
publishable: true
held_reason: null
lon: -109.4291362
lat: 47.060634
eave_height_m: 5.05
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001408.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001408.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001408
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: high
  provisional: true
  footprint_mismatch: 'Major: Overture/OSM footprint is an 18.65x15.8m rotated rectangle, far larger than
    the house in the photos (~14.6m facade, ~9.8m deep by door/ridge proportion); evidence-sized model
    centered in footprint with front parallel to SE edge, margins left empty; footprint likely over-traced/merged
    and needs join review.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/85001408.py
model_file: models/montana/fergus/models-by-gers/0caf3567-4805-4f16-8cf2-984ee44a0949.gltf
index: models/montana/fergus/index.yaml
---

# 85001408 — Huntoon Residence

722 W. Water, Lewistown, Fergus County, Montana.

Status **finished**. GERS `0caf3567-4805-4f16-8cf2-984ee44a0949`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85001408.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one and one-half story cut stone residence
- dominant medium slope wood shingle gable roof
- gabled eave dormer over a solarium and gabled roof dormers on either side of the main gable
- solarium features four ganged fixed windows in the configuration of subtle keyhole arches
- porch is supported by cut stone columns
- barge boards are curved at the eave

## Footprint mismatch

Major: Overture/OSM footprint is an 18.65x15.8m rotated rectangle, far larger than the house in the photos (~14.6m facade, ~9.8m deep by door/ridge proportion); evidence-sized model centered in footprint with front parallel to SE edge, margins left empty; footprint likely over-traced/merged and needs join review.

## Gaps

- MAJOR footprint mismatch: see footprintMismatch; evidence-sized model centered in oversized footprint
- Overture ML height 5.05m/manifest total 8.14m overridden; eave 3.7m/ridge 6.6m/dormer 7.05m/chimney cap 7.7m by photo
- Rear elevation and rear dormer inferred from text (no rear photo); trapezoidal SW dormer side windows approximated as small rectangles
- Elliptical door glass approximated with a disc; curved barge approximated with segmented trim strips

## Judge / review summary

_No judge/review summary recorded in index.yaml._
