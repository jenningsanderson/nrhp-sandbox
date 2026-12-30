---
nrhp_ref: '94000922'
nrhp_refs_all:
- '94000922'
name: Woll House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 905 Fourth AVe. W.
gers_id: 2eaefc66-40b2-4e1f-b897-0b8d7e806736
status: finished
publishable: true
held_reason: null
lon: -114.31614655555556
lat: 48.18885515555556
eave_height_m: 5.36
total_height_m: 8.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000922.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000922.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000922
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
  footprint_mismatch: 'Minor: footprint ~15.5x11m grid-rotated fits house+front porch+south addition;
    porch/addition split is interpretation of text+photos. Detached two-car garage at NE corner (photo
    p.7) is a separate contributing resource, excluded from this model.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000922.py
model_file: models/montana/flathead/models-by-gers/2eaefc66-40b2-4e1f-b897-0b8d7e806736.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31614655555556
  lat: 48.18885515555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000009000000470f327f3b945cc0e3384b242c184840a118b4eb39945cc0d7b8a3a42c184840419ab1683a945cc0facacd812f184840042ed9c23d945cc0d009a1832e1848409f515f3b3d945cc01fe16a532b184840889fff1e3c945cc096b5a8aa2b1848405ef23ff93b945cc0202922c32a18484005099b4b3b945cc043d1f2f22a184840470f327f3b945cc0e3384b242c184840
  bbox:
  - -114.3162696
  - 48.188805
  - -114.3160352
  - 48.1889498
  index_anchor_offset_m: 3.99
---

# 94000922 — Woll House

905 Fourth AVe. W., Kalispell, Flathead County, Montana.

Status **finished**. GERS `2eaefc66-40b2-4e1f-b897-0b8d7e806736`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000922.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- clipped gable roof covered with composition shingles
- The siding is narrow-reveal clapboard siding, and the eaves are returned
- The full-width front porch is supported by Tuscan columns, and a bay window extends onto the porch
- front set of Palladian windows) have small diamond-shaped panes
- Two paired sets of second-floor windows project from the north and south elevations
- a one-room addition was built onto the south of the house

## Footprint mismatch

Minor: footprint ~15.5x11m grid-rotated fits house+front porch+south addition; porch/addition split is interpretation of text+photos. Detached two-car garage at NE corner (photo p.7) is a separate contributing resource, excluded from this model.

## Gaps

- Detached garage (photo p.7) excluded - separate resource
- Diamond-pane pattern approximated with dense mullions; lattice porch skirt approximated solid
- North/rear fenestration partly inferred
- Clapboard colour estimated from B/W photos (dark in photos)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
