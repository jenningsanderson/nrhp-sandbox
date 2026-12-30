---
nrhp_ref: '94000893'
nrhp_refs_all:
- '94000893'
name: Houtz House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 822 Fifth Ave. W.
gers_id: 0a084818-706d-4292-bf3a-aeb6f3634b9e
status: finished
publishable: true
held_reason: null
lon: -114.31846279999999
lat: 48.1892064
eave_height_m: 4.16
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000893.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000893.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000893
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Moderate: footprint 9.72x13.64m rectangle includes main block plus rear wing/garage
    area; modeled main block 10.4m deep with low rear wing inside the footprint; attached garage at NW
    extends beyond the modeled wing.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000893.py
model_file: models/montana/flathead/models-by-gers/0a084818-706d-4292-bf3a-aeb6f3634b9e.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31846279999999
  lat: 48.1892064
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000d5ec815660945cc0f67ea31d3718484051f4c0c760945cc0f4160fef39184840917bbaba63945cc09bff571d3918484015747b4963945cc09d67ec4b36184840d5ec815660945cc0f67ea31d37184840
  bbox:
  - -114.318587
  - 48.189157
  - -114.31838
  - 48.189268
  index_anchor_offset_m: 1.68
---

# 94000893 — Houtz House

822 Fifth Ave. W., Kalispell, Flathead County, Montana.

Status **finished**. GERS `0a084818-706d-4292-bf3a-aeb6f3634b9e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000893.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story Italianate-style residence
- exterior walls sheathed in clapboard with wood shingles in the gable ends
- gabled front dormer has an arched window and decorative wood shinglework
- entry porch has brick supports for Tuscan columns
- wide, bracket-supported eaves
- dentils under the entry cornice

## Footprint mismatch

Moderate: footprint 9.72x13.64m rectangle includes main block plus rear wing/garage area; modeled main block 10.4m deep with low rear wing inside the footprint; attached garage at NW extends beyond the modeled wing.

## Gaps

- Overture ML height 4.16m overridden: too low for two stories; eave 6.2m/ridge 9.0m/dormer 9.2m by photo proportion
- Attached NW garage (photo p.3, behind house) not separately modeled; low rear wing inside footprint represents rear addition
- Rear dormer form inferred from photos pp.5/9; interior/rear fenestration partly inferred
- Wall color near-white clapboard; nomination photos are B/W, exact paint color unstated

## Judge / review summary

_No judge/review summary recorded in index.yaml._
