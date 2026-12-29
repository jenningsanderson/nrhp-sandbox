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
lon: -114.3161525
lat: 48.188891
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
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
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
