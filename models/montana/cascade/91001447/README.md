---
nrhp_ref: '91001447'
nrhp_refs_all:
- '91001447'
name: Ursuline Academy
state: montana
county: Cascade
county_slug: cascade
city: Great Falls
address: 2300 Central Ave.
gers_id: ac6c592a-90ee-4899-a635-c32832852df5
status: finished
publishable: true
held_reason: null
lon: -111.2669905
lat: 47.5046613
eave_height_m: 11.3
total_height_m: 20.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001447.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001447.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001447
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91001447.py
model_file: models/montana/cascade/models-by-gers/ac6c592a-90ee-4899-a635-c32832852df5.gltf
index: models/montana/cascade/index.yaml
---

# 91001447 — Ursuline Academy

2300 Central Ave., Great Falls, Cascade County, Montana.

Status **finished**. GERS `ac6c592a-90ee-4899-a635-c32832852df5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001447.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- plan size of the structure occupies an overall dimension of 176' x 130'
- four story brick bearing wall construction with three and one half of those stories projecting above grade
- a square tower centered above the "head" of the cross and the main entrance to the building, extends an additional two stories
- The roofs of the building and tower are flat, and they are sheltered by crenellated parapets
- projecting six-story tower/entry bay
- five equally spaced windows

## Gaps

- Detached contributing gymnasium/dormitory SW of academy is not in matched footprint and is not modeled in this glTF.
- Tower height inferred (+2 stories/photo ratio); stair halls represented as vestibule projections on north face rather than full recessed lower masses (footprint north edge is near-straight).
- Gargoyles/date panels/lettering simplified to pinnacles, cross and trim panels; no photo textures.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
