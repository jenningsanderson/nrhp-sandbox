---
nrhp_ref: '86003695'
nrhp_refs_all:
- '86003695'
name: Apgar Fire Lookout
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: Near Lake McDonald
gers_id: aa05111a-103d-46ff-94c2-7f50cfb70e3b
status: finished
publishable: true
held_reason: null
lon: -114.02085502
lat: 48.518096639999996
eave_height_m: 3.0
total_height_m: 6.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003695.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003695.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003695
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
  footprint_mismatch: 'Minor: Overture footprint 4.81x4.96m matches the catwalk extent; cab modeled at
    stated 14x14 ft (4.27m) inside it, external stair projects beyond footprint as in photo.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86003695.py
model_file: models/montana/flathead/models-by-gers/aa05111a-103d-46ff-94c2-7f50cfb70e3b.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.02085502
  lat: 48.518096639999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000005d68531a56815cc0414a4794514248404526851e56815cc0b3c3a92050424840a5ec3e1155815cc03646a11b50424840bd2e0d0d55815cc0c4cc3e8f514248405d68531a56815cc0414a479451424840
  bbox:
  - -114.0208813
  - 48.5180697
  - -114.0208161
  - 48.5181146
  index_anchor_offset_m: 0.68
---

# 86003695 — Apgar Fire Lookout

Near Lake McDonald, West Glacier, Flathead County, Montana.

Status **finished**. GERS `aa05111a-103d-46ff-94c2-7f50cfb70e3b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86003695.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, square, frame building with asphalt shingles on a pyramidal hip roof
- each story containing 196 square feet
- concrete and stone foundation and has lapboard siding
- lower level has solid walls with an entry
- upper level is reached by a stairway, has double pane windows on four sides, and is surrounded by a frame catwalk
- 14xl4-ft. house set on a 10-ft. tower with catwalk

## Footprint mismatch

Minor: Overture footprint 4.81x4.96m matches the catwalk extent; cab modeled at stated 14x14 ft (4.27m) inside it, external stair projects beyond footprint as in photo.

## Gaps

- Stair face orientation not captioned in photo; placed on south face, inferred
- Heights estimated from 10-ft tower + cab + roof (no total given)
- Antenna masts in photo excluded as later additions

## Judge / review summary

_No judge/review summary recorded in index.yaml._
