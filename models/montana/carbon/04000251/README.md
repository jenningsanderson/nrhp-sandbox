---
nrhp_ref: '04000251'
nrhp_refs_all:
- '04000251'
name: Bearcreek Bank
state: montana
county: Carbon
county_slug: carbon
city: Beacreek
address: Main and Second Sts.
gers_id: 1ce39548-e4ef-43c5-a795-b64cc6741b0c
status: finished
publishable: true
held_reason: null
lon: -109.15831619999999
lat: 45.1611158
eave_height_m: 2.77
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000251.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000251.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000251
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture polygon 15.15x27.64m merges the bank with the adjacent post office
    to the west (S7) and land/buildings to the north. Model is the bank only (7.6x14.5m) at the SE corner:
    south facade on the polygon south edge, east wall on its east edge; western/northern footprint left
    empty.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/04000251.py
model_file: models/montana/carbon/models-by-gers/1ce39548-e4ef-43c5-a795-b64cc6741b0c.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -109.15831619999999
  lat: 45.1611158
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000e97c7896204a5bc0f44f70b1a2944640232d95b7234a5bc0c5cbd3b9a2944640f4a8f8bf234a5bc01c5e10919a944640baf8db9e204a5bc04ce2ac889a944640e97c7896204a5bc0f44f70b1a2944640
  bbox:
  - -109.158432
  - 45.160966
  - -109.158239
  - 45.161216
  index_anchor_offset_m: 3.13
---

# 04000251 — Bearcreek Bank

Main and Second Sts., Beacreek, Carbon County, Montana.

Status **finished**. GERS `1ce39548-e4ef-43c5-a795-b64cc6741b0c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/04000251.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story Romanesque Revival-style building
- oriented north to south and faces south onto Main Street
- shed roof flanked by parapet walls
- facade (south) and east elevations of the bank are composed of rough-faced sandstone blocks
- primary entry is centrally located on the facade and is recessed
- entry and flanking window openings are arched with sandstone voussoirs and keystones

## Footprint mismatch

MAJOR: Overture polygon 15.15x27.64m merges the bank with the adjacent post office to the west (S7) and land/buildings to the north. Model is the bank only (7.6x14.5m) at the SE corner: south facade on the polygon south edge, east wall on its east edge; western/northern footprint left empty.

## Gaps

- Depth 14.5m inferred from east fenestration (3 windows + north entry); no east/rear photo in nomination.
- Parapet 5.1m / facade 7.6m from photo+door proportion; Overture ML height 2.77m rejected (below arch tops).
- Shed-roof slope direction inferred (down to north) behind parapets.
- West board-and-batten/stucco split per S7; exact batten spacing inferred.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
