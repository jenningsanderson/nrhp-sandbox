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
lon: -108.91194903636364
lat: 45.3931815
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
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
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
anchor:
  lon: -108.91194903636364
  lat: 45.3931815
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000b0000001dbcc0f65d3a5bc09869fb5756b24640d33c36b8633a5bc0aaa6da5d56b24640263b91bb633a5bc018ffe32950b24640e93b09b65b3a5bc04883802150b24640b39b74b65b3a5bc0b4812a244fb24640c0c293275a3a5bc01fc253234fb24640cce37a255a3a5bc03596557d53b246409c734b065b3a5bc0c9552c7e53b24640dd34c7035b3a5bc0f11e566e58b24640be9c7ef55d3a5bc0441db17158b246401dbcc0f65d3a5bc09869fb5756b24640
  bbox:
  - -108.9123372
  - 45.3930401
  - -108.9117521
  - 45.3933241
  index_anchor_offset_m: 10.3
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
