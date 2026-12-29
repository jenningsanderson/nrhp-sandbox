---
nrhp_ref: '85000643'
nrhp_refs_all:
- '85000643'
name: Fisher, Burr, House
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 712 S. Willson Ave.
gers_id: 68a3ed7a-1a8a-42e4-b8a5-3a70e87fd58e
status: finished
publishable: true
held_reason: null
lon: -111.0384041
lat: 45.6719204
eave_height_m: 7.2
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000643.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000643.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000643
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: Overture polygon ~19x20m near-square, larger than house (~16m front x 13.5m deep
    incl. porch/U legs); likely merged with NE garage / ML over-extent east. Model inset to west front
    edge, east portion left empty. NE garage is a separate contributing building, not modelled.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/85000643.py
model_file: models/montana/gallatin/models-by-gers/68a3ed7a-1a8a-42e4-b8a5-3a70e87fd58e.gltf
index: models/montana/gallatin/index.yaml
---

# 85000643 — Fisher, Burr, House

712 S. Willson Ave., Bozeman, Gallatin County, Montana.

Status **finished**. GERS `68a3ed7a-1a8a-42e4-b8a5-3a70e87fd58e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000643.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story masonry structure, a period revival designed in the Mission Style
- brick bearing walls of the building are stuccoed and painted
- arcaded porch across the front of the building that has five large arched openings on the front (west) and one at each end on the north and south
- flight of 7 steps leads from the sidewalk through the central arch
- curvilinear gable accented by a modified quatrefoil window
- hipped roof was originally covered with Spanish clay tile

## Footprint mismatch

Overture polygon ~19x20m near-square, larger than house (~16m front x 13.5m deep incl. porch/U legs); likely merged with NE garage / ML over-extent east. Model inset to west front edge, east portion left empty. NE garage is a separate contributing building, not modelled.

## Gaps

- Arcade openings are dark inset arch geometry, not true voids
- 18-light casement glazing simplified to mullioned panels
- NE garage/barn (separate contributing building) not modelled
- Heights photo-proportioned; Overture eave 7.2m rejected

## Judge / review summary

_No judge/review summary recorded in index.yaml._
