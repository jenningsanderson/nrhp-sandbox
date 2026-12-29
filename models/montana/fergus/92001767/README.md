---
nrhp_ref: '92001767'
nrhp_refs_all:
- '92001767'
name: House at 805 W. Watson
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 805 W. Watson
gers_id: da523c07-54db-43da-a393-87be92145093
status: finished
publishable: true
held_reason: null
lon: -109.4298945
lat: 47.0604685
eave_height_m: 4.08
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001767.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001767.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001767
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Overture/OSM rectangle 8.77x21.49m rotated 45deg is far too long for cottage+rear
    addition (neighbours 13.7-14.3m deep): stone house sculpted 8.76x11.0m rooted at NW front, wood addition
    to 14.5m total, SE remainder (~7m, likely merged rear structure/garage) not modeled.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/92001767.py
model_file: models/montana/fergus/models-by-gers/da523c07-54db-43da-a393-87be92145093.gltf
index: models/montana/fergus/index.yaml
---

# 92001767 — House at 805 W. Watson

805 W. Watson, Lewistown, Fergus County, Montana.

Status **finished**. GERS `da523c07-54db-43da-a393-87be92145093`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001767.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- single-story coursed stone residence is rectangular in plan except for a recessed corner to provide a covered entry at the northeast corner
- Originally, this small porch with a wooden floor housed two entrances
- narrow dimension of the rectangle parallels the street
- roof is hipped wood shingle
- roof is a complete rectangle and projects over the entry
- cantilevered porch roof corner is supported by a single turned wooden column

## Footprint mismatch

Overture/OSM rectangle 8.77x21.49m rotated 45deg is far too long for cottage+rear addition (neighbours 13.7-14.3m deep): stone house sculpted 8.76x11.0m rooted at NW front, wood addition to 14.5m total, SE remainder (~7m, likely merged rear structure/garage) not modeled.

## Gaps

- Photos pp.1/3 handedness inconsistent about recessed corner; text NE corner followed
- Footprint SE remainder (~7m) not modeled -- see footprintMismatch
- Rear addition exact size/position inferred from text (not in photos)
- Side window count equally-spaced per text, partly screened in photos
- Overture ML height 4.08m between eave and ridge; heights by photo proportion

## Judge / review summary

_No judge/review summary recorded in index.yaml._
