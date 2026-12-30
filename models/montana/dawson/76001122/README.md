---
nrhp_ref: '76001122'
nrhp_refs_all:
- '76001122'
name: Krug, Charles, House
state: montana
county: Dawson
county_slug: dawson
city: Glendive
address: 103 N. Douglas St.
gers_id: f2ba103b-230f-4305-93ce-81052adb1973
status: finished
publishable: true
held_reason: null
lon: -104.7169778
lat: 47.1059664
eave_height_m: 3.75
total_height_m: 12.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001122.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001122.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001122
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Moderate: ML footprint 17.4x15.0m vs stated house 53x42.25ft (16.2x12.9m). Depth
    12.9m + east porch/terrace fits 17.4m; width kept at polygon 15.0m rather than stated 16.2m to stay
    inside footprint. Rear steps extend ~1.4m west of polygon.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/76001122.py
model_file: models/montana/dawson/models-by-gers/f2ba103b-230f-4305-93ce-81052adb1973.gltf
index: models/montana/dawson/index.yaml
anchor:
  lon: -104.7169778
  lat: 47.1059664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000006dfe5f75e42d5ac0812040868e8d4740bd1de1b4e02d5ac0529ca38e8e8d4740a5db12b9e02d5ac032e719fb928d474056bc9179e42d5ac0616bb6f2928d47406dfe5f75e42d5ac0812040868e8d4740
  bbox:
  - -104.71707
  - 47.105912
  - -104.71684
  - 47.106048
  index_anchor_offset_m: 2.29
---

# 76001122 — Krug, Charles, House

103 N. Douglas St., Glendive, Dawson County, Montana.

Status **finished**. GERS `f2ba103b-230f-4305-93ce-81052adb1973`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/76001122.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- first floor to be raised four feet from the ground on a sandstone foundation
- entrance to the two-story structure on the northeast side
- wide porch ascended by stone steps and square wood columns supporting a triangular pediment
- projecting brick quoins
- Dormer windows project from each side of the hipped roof
- slate roof is capped with galvanized-iron finials and iron rods support three tall chimneys

## Footprint mismatch

Moderate: ML footprint 17.4x15.0m vs stated house 53x42.25ft (16.2x12.9m). Depth 12.9m + east porch/terrace fits 17.4m; width kept at polygon 15.0m rather than stated 16.2m to stay inside footprint. Rear steps extend ~1.4m west of polygon.

## Gaps

- Footprint width discrepancy (see mismatch); principal facade east toward Douglas St per photo caption, porch offset north for NE entrance - exact rotation vs cardinal ML polygon not surveyed.
- Eave 8.7/ridge 11.6/chimneys 12.9m from stated 4ft raise + 11ft ceilings + photo proportion; ML height 3.75m rejected outright for 2-storey mansion.
- Bay window modeled rectangular (photo bay is angled/polygonal); dormer count 5 inferred from 'each side' + photos.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
