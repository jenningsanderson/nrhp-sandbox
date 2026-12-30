---
nrhp_ref: '05000564'
nrhp_refs_all:
- '05000564'
name: Erb, Abraham and Carrie, House
state: montana
county: Yellowstone
county_slug: yellowstone
city: Laurel
address: 110 4th Ave.
gers_id: 995d04fd-08fc-4c3a-bb91-45fadce80ae1
status: finished
publishable: true
held_reason: null
lon: -108.7764047
lat: 45.66985828888889
eave_height_m: 4.16
total_height_m: 6.74
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000564.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000564.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000564
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint L 18.9x13.6m fits house massing (north front-gable block protrudes east,
    south block recessed, west saltbox/rear porch), but open front porch in ell lies east of polygon and
    rear enclosed porch projects slightly west; contributing outbuildings are outside footprint.
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/05000564.py
model_file: models/montana/yellowstone/models-by-gers/995d04fd-08fc-4c3a-bb91-45fadce80ae1.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.7764047
  lat: 45.66985828888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000090000006b9db81caf315bc0ab1386b7bdd54640be9b1320af315bc08018d7aebfd546403acb2c42b1315bc0d91b21a8bfd54640dbabea40b1315bc0e61192bbbed546402d003219b3315bc0d4d4b2b5bed54640b0822914b3315bc0119dafa3bbd5464041ed5cbdaf315bc0a05797aebbd5464094ebb7c0af315bc08194d8b5bdd546406b9db81caf315bc0ab1386b7bdd54640
  bbox:
  - -108.7765563
  - 45.6697888
  - -108.776313
  - 45.6699122
  index_anchor_offset_m: 5.61
---

# 05000564 — Erb, Abraham and Carrie, House

110 4th Ave., Laurel, Yellowstone County, Montana.

Status **finished**. GERS `995d04fd-08fc-4c3a-bb91-45fadce80ae1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000564.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- house faces east onto Fourth Avenue, its side gable bay to the south and the front gable portion to the north
- raised, shed-roofed, open porch fills the space within the ell
- turned posts and decorative brackets
- gabled pediment invites visitors to the porch
- suspended frieze of spindlework
- entry door, with a modern metal storm, is set at a forty-five degree angle

## Footprint mismatch

Footprint L 18.9x13.6m fits house massing (north front-gable block protrudes east, south block recessed, west saltbox/rear porch), but open front porch in ell lies east of polygon and rear enclosed porch projects slightly west; contributing outbuildings are outside footprint.

## Gaps

- Contributing carriage house/garage and hired man's house are separate buildings not in footprint, not modeled; noncontributing carport also not modeled
- Open porch sits east of footprint polygon in the ell (porch not in OSM polygon)
- Spindlework/brackets approximated; lattice transom simplified
- Steel siding (1977) over clapboard modeled as light clapboard; exact color not stated
- Chimney rises above ridge

## Judge / review summary

_No judge/review summary recorded in index.yaml._
