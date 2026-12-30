---
nrhp_ref: '94000908'
nrhp_refs_all:
- '94000908'
name: Rogers House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 380 Fifth Ave. E. N.
gers_id: 9543ea5c-191f-463b-97d6-671e6d2d1e29
status: finished
publishable: true
held_reason: null
lon: -114.30863199999999
lat: 48.2050942
eave_height_m: 3.63
total_height_m: 8.48
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000908.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000908.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000908
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: true
  footprint_mismatch: 'Overture footprint is a simplified 14.9x8.6m rectangle: turret, front/north porches,
    bay and rear wing are not articulated in it. Model allocates main block + east porch + west hip-roof
    rear wing inside the rectangle; split is interpretation of text+photos. ML eave 3.63m rejected for
    2 stories (eave 5.6m), Overture total 8.48m kept as ridge.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000908.py
model_file: models/montana/flathead/models-by-gers/9543ea5c-191f-463b-97d6-671e6d2d1e29.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.30863199999999
  lat: 48.2050942
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000a4367172bf935cc0492a53cc411a48403718eab0c2935cc0027e8d24411a4840e4bd6a65c2935cc05740a19e3e1a484051dcf126bf935cc09eec66463f1a4840a4367172bf935cc0492a53cc411a4840
  bbox:
  - -114.308758
  - 48.205036
  - -114.308542
  - 48.205133
  index_anchor_offset_m: 1.71
---

# 94000908 — Rogers House

380 Fifth Ave. E. N., Kalispell, Flathead County, Montana.

Status **finished**. GERS `9543ea5c-191f-463b-97d6-671e6d2d1e29`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000908.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Gothic Revival-style lancet windows on the east (front) and west elevations that extend into the steeply pitched gables
- two-story hexagonal turret on the northeast corner
- two round windows
- decorative wood shinglework in the gable ends
- the bay window
- fullwidth front porch has Tuscan porch supports

## Footprint mismatch

Overture footprint is a simplified 14.9x8.6m rectangle: turret, front/north porches, bay and rear wing are not articulated in it. Model allocates main block + east porch + west hip-roof rear wing inside the rectangle; split is interpretation of text+photos. ML eave 3.63m rejected for 2 stories (eave 5.6m), Overture total 8.48m kept as ridge.

## Gaps

- Scrollwork/turned spindles and contrasting shingle paint simplified to geometry/color blocks
- Interior/kitchen doors not modeled
- Exact main/rear-wing split inside simplified footprint is inferred

## Judge / review summary

_No judge/review summary recorded in index.yaml._
