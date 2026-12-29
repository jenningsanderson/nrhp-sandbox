---
nrhp_ref: '87001219'
nrhp_refs_all:
- '87001219'
name: Corey House
state: montana
county: Carbon
county_slug: carbon
city: Bridger
address: 106 N. E St.
gers_id: 75363cb5-3059-4d44-ad9f-22fa3d31007d
status: finished
publishable: true
held_reason: null
lon: -108.9070215
lat: 45.295966
eave_height_m: 5.45
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001219.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001219.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001219
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: ML footprint 19.7x11.9m modeled as east main + SW lower wing; polygonal turret bay
    protrudes south of ML south edge and east stone chimney east of edge (evidence form from photo/text).
    Ridge/eave keep Overture/manifest 9.64/5.45m, consistent with photo.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001219.py
model_file: models/montana/carbon/models-by-gers/75363cb5-3059-4d44-ad9f-22fa3d31007d.gltf
index: models/montana/carbon/index.yaml
---

# 87001219 — Corey House

106 N. E St., Bridger, Carbon County, Montana.

Status **finished**. GERS `75363cb5-3059-4d44-ad9f-22fa3d31007d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001219.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- both are oriented to the east with full width front porches spanning the front facades
- Locally quarried sandstone block was used for the building foundation to the first floor sill level
- used for the exterior chimney on the east elevation
- front porch has been enclosed, but the large windows continue to give it an open appearance
- Two shed roof dormers project from the gable roof plane on the front portion of the house and three dormers project from the rear hipped roof
- entry is finished with fixed bevelled glass side lights with a tripartite, leaded bevel glass transom

## Footprint mismatch

ML footprint 19.7x11.9m modeled as east main + SW lower wing; polygonal turret bay protrudes south of ML south edge and east stone chimney east of edge (evidence form from photo/text). Ridge/eave keep Overture/manifest 9.64/5.45m, consistent with photo.

## Gaps

- Section 7 OCR partly garbled mid-description; some dormer/window details from photo only
- Companion Glidden House next door separate, not modeled
- Asbestos-over-shingle siding as light clapboard texture; leaded/bevelled glass as geometry only
- Rear (north) dormer count from text (three), positions inferred

## Judge / review summary

_No judge/review summary recorded in index.yaml._
