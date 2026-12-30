---
nrhp_ref: '91000373'
nrhp_refs_all:
- '91000373'
name: Ping, J. J., House
state: montana
county: Big Horn
county_slug: big_horn
city: Hardin
address: 119 W. Sixth St.
gers_id: 28533ac0-ec21-40f6-87d3-0d01d14af3db
status: finished
publishable: true
held_reason: null
lon: -107.60788520000001
lat: 45.7344908
eave_height_m: 4.76
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000373.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000373.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000373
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
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000373.py
model_file: models/montana/big_horn/models-by-gers/28533ac0-ec21-40f6-87d3-0d01d14af3db.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.60788520000001
  lat: 45.7344908
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000bebc00fbe8e65ac04c35b39602de46407978cf81e5e65ac04c35b39602de46407978cf81e5e65ac02db4739a05de4640bebc00fbe8e65ac02db4739a05de4640bebc00fbe8e65ac04c35b39602de4640
  bbox:
  - -107.60797
  - 45.734454
  - -107.607758
  - 45.734546
  index_anchor_offset_m: 1.94
---

# 91000373 — Ping, J. J., House

119 W. Sixth St., Hardin, Big Horn County, Montana.

Status **finished**. GERS `28533ac0-ec21-40f6-87d3-0d01d14af3db`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000373.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1*2 story, wood frame, Craftsman style residence sets on a concrete foundation and has a gable roof with asphalt composition shingles
- eaves have simple rafter ends with simple bracket supports at the gable ends
- two shed-roofed dormers, facing north and south, have three 3-over-l, double-hung wood sash windows, and exterior wood shingle siding
- wood shingles extend from the foundation to the sills of the first floor windows; narrow lap siding covers to the headers; wider lap siding covers the upper portions of the gable ends
- full width front porch is set under the main body of the roof and is screened
- brick chimney, located in the north center portion of the roof has a corbelled top

## Gaps

- Footprint mismatch flagged: provisional/low-confidence 16.47x10.17m rectangle is wider than the square-massing house in photo; modeled 11.6m house + west garage within footprint rather than stretching house.
- Porch in photo is enclosed with window band (text: screened); modeled enclosed as photographed. Rear/north dormer from text, not photographed; side/rear windows inferred.
- Heights inferred (no ridge height in text; Overture 4.76m ambiguous); siding bands shown by trim strips, one wall material. No photo textures.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
