---
nrhp_ref: '94000903'
nrhp_refs_all:
- '94000903'
name: McGee House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 454 First Ave. E. N.
gers_id: e5a23c3c-d2f2-45c3-a7d3-8dd8e86bb295
status: finished
publishable: true
held_reason: null
lon: -114.31474720000001
lat: 48.204449999999994
eave_height_m: 5.21
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000903.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000903.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000903
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: true
  footprint_mismatch: 'MAJOR: Overture/OSM polygon 17.3x9.0m long axis E-W is transposed/merged vs evidence
    (east front is the long facade, ridge N-S, photos pp.1,3,5). House sculpted to evidence form 12.6m
    N-S (street tilt) x 8.8m E-W at east/centre of polygon, extending beyond polygon N-S; western polygon
    area left empty (likely garage/neighbour). Coordinator should re-check match/footprint.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000903.py
model_file: models/montana/flathead/models-by-gers/e5a23c3c-d2f2-45c3-a7d3-8dd8e86bb295.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31474720000001
  lat: 48.204449999999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000990f087426945cc07efd101b2c1a48408d7bf31b26945cc0624cfa7b291a4840dd9a745b22945cc05b5b785e2a1a4840d0ecbab722945cc04888f2052d1a4840990f087426945cc07efd101b2c1a4840
  bbox:
  - -114.314847
  - 48.204391
  - -114.314597
  - 48.204499
  index_anchor_offset_m: 1.96
---

# 94000903 — McGee House

454 First Ave. E. N., Kalispell, Flathead County, Montana.

Status **finished**. GERS `e5a23c3c-d2f2-45c3-a7d3-8dd8e86bb295`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000903.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story residence has a hipped gable roof and stucco siding
- wide eaves are supported by brackets
- most distinctive feature is the eyebrow dormer on the east (front) of the house
- front porch has stuccoed porch supports connected by arches
- windows are four-over-one-light wooden double-hung units
- house sits on a full concrete basement

## Footprint mismatch

MAJOR: Overture/OSM polygon 17.3x9.0m long axis E-W is transposed/merged vs evidence (east front is the long facade, ridge N-S, photos pp.1,3,5). House sculpted to evidence form 12.6m N-S (street tilt) x 8.8m E-W at east/centre of polygon, extending beyond polygon N-S; western polygon area left empty (likely garage/neighbour). Coordinator should re-check match/footprint.

## Gaps

- MAJOR footprint mismatch (see footprintMismatch); house dimensions 12.6x8.8m estimated from photo proportions, not surveyed
- Rear two-car garage is a second contributing building (photos pp.9,11) and is NOT modeled — house only
- Eyebrow dormer cap is segmented geometry, not a smooth curved roof surface
- Decorative chimney brickwork simplified to banded panels; chimney total 8.2m, ridge 7.0m, eave 3.7m by photo proportion (Overture 5.21m ambiguous)
- West/rear window positions inferred; west dormer from text only

## Judge / review summary

_No judge/review summary recorded in index.yaml._
