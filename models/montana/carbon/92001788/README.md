---
nrhp_ref: '92001788'
nrhp_refs_all:
- '92001788'
name: Fromberg High School
state: montana
county: Carbon
county_slug: carbon
city: Fromberg
address: Kids Ct.
gers_id: ae5e708f-a91f-4122-99e9-386346de9d9e
status: finished
publishable: true
held_reason: null
lon: -108.9120711
lat: 45.3932165
eave_height_m: 6.66
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001788.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001788.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001788
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: ML footprint zones used (south-east front x=22.0, north-east front x=17.9 set back
    4.1m, west gym block); tower placed at junction projecting to x=22.4 bridging setback. Photo p.1 wings
    look near-flush, so north setback may be ML error. Overture ML height 6.66m rejected; parapet 10.2m/tower
    11.3m by photo proportion (basement+2 stories+parapet).
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/92001788.py
model_file: models/montana/carbon/models-by-gers/ae5e708f-a91f-4122-99e9-386346de9d9e.gltf
index: models/montana/carbon/index.yaml
---

# 92001788 — Fromberg High School

Kids Ct., Fromberg, Carbon County, Montana.

Status **finished**. GERS `ae5e708f-a91f-4122-99e9-386346de9d9e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001788.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- entry tower on the east projects between the classroom/office wing and the auditorium wing
- massive, concrete surround with curved fluted corners
- entry is accessed by several concrete steps between low concrete block rails
- eight-over-eight, double-hung window with wood sash and a six-light transom; the windows extend the length of the tower to the parapet
- builtup roof completely hemmed by a tall, flat parapet
- continuous belt courses of concrete

## Footprint mismatch

ML footprint zones used (south-east front x=22.0, north-east front x=17.9 set back 4.1m, west gym block); tower placed at junction projecting to x=22.4 bridging setback. Photo p.1 wings look near-flush, so north setback may be ML error. Overture ML height 6.66m rejected; parapet 10.2m/tower 11.3m by photo proportion (basement+2 stories+parapet).

## Gaps

- North wing setback in ML footprint vs near-flush wings in photo p.1 (see footprintMismatch)
- Overture ML height 6.66m too low for basement+2 stories+parapet; photo-proportion heights used
- 'HIGH SCHOOL' fascia lettering represented as panel, no text geometry
- Curved fluted surround corners simplified to stepped concrete surround
- Window sash replacement/infill variations not modeled bay-by-bay; chimney stack height approximate

## Judge / review summary

_No judge/review summary recorded in index.yaml._
