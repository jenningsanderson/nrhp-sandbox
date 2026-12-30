---
nrhp_ref: 00001519
nrhp_refs_all:
- 00001519
name: Sheehan Boardinghouse
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: 412 E. Third St.
gers_id: 63f71021-06de-47fb-b2b7-80e035173e72
status: finished
publishable: true
held_reason: null
lon: -112.94829244444445
lat: 46.12768422222222
eave_height_m: 6.46
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001519.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001519.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001519
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'MAJOR: Microsoft ML footprint merges the boardinghouse with the adjacent gabled
    house to the east (photo p.1 right) and the porch. Model is the 9.6m-wide brick block along the west/south
    footprint edges; the eastern portion of the polygon (neighbor house) is left empty.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/00001519.py
model_file: models/montana/deer_lodge/models-by-gers/63f71021-06de-47fb-b2b7-80e035173e72.gltf
index: models/montana/deer_lodge/index.yaml
anchor:
  lon: -112.94829244444445
  lat: 46.12768422222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000009000000635e471cb23c5cc06d3a02b85910474093c83ec8b23c5cc0ecf7c43a55104740e2cd1abcaf3c5cc0c364aa6054104740dc10e335af3c5cc0a9a0a2ea57104740ed612f14b03c5cc02c7fbe2d5810474035289a07b03c5cc07fd93d79581047404c50c3b7b03c5cc0323cf6b358104740c39acaa2b03c5cc0d8f0f44a59104740635e471cb23c5cc06d3a02b859104740
  bbox:
  - -112.948412
  - 46.127575
  - -112.948194
  - 46.127738
  index_anchor_offset_m: 4.74
---

# 00001519 — Sheehan Boardinghouse

412 E. Third St., Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `63f71021-06de-47fb-b2b7-80e035173e72`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00001519.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 2-story, flat-roofed brick boardinghouse
- Pressed brick composes the exterior walls
- detailed brick cornice and a belt course, composed of a double row of header brick, define the parapet wall
- Two end-wall chimneys appear
- original, hip-roofed porch across the lower level
- Original rectangular wood columns support the asphalt-shingled hip roof, and lap siding covers the solid balustrade

## Footprint mismatch

MAJOR: Microsoft ML footprint merges the boardinghouse with the adjacent gabled house to the east (photo p.1 right) and the porch. Model is the 9.6m-wide brick block along the west/south footprint edges; the eastern portion of the polygon (neighbor house) is left empty.

## Gaps

- Detached 1930 garage (photos pp.5,7,9) is outside the GERS footprint - not modeled.
- Porch glazing pattern approximated from p.1; text describes open porch with solid balustrade.
- Parapet 7.45m/chimney 8.3m by photo proportion; Overture ML height 6.46m judged low for two tall stories plus cornice.
- Rear shed porch depth inferred; it extends slightly beyond ML polygon north edge.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
