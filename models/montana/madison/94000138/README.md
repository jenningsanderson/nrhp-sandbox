---
nrhp_ref: '94000138'
nrhp_refs_all:
- '94000138'
name: Rossiter, H. D., Building
state: montana
county: Madison
county_slug: madison
city: Sheridan
address: 115 S. Main St.
gers_id: 5d01b323-0235-49ae-94a4-2835e9bee1eb
status: finished
publishable: true
held_reason: null
lon: -112.1966682
lat: 45.455862
eave_height_m: 3.18
total_height_m: 8.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000138.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000138.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000138
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: GERS footprint 49.1x13.7m merges historic store with east frame abutment
    and 1979 rear warehouse. Modeled historic store only, 13.7m wide x 36m deep from west facade; rear
    ~13m of polygon left empty. Do not scale model to full polygon.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000138.py
model_file: models/montana/madison/models-by-gers/5d01b323-0235-49ae-94a4-2835e9bee1eb.gltf
index: models/montana/madison/index.yaml
anchor:
  lon: -112.1966682
  lat: 45.455862
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000b5dfda89920c5cc01e3526c45cba46403929cc7b9c0c5cc0b51a12f758ba4640994baab69b0c5cc0da8cd31055ba4640fdbfeac8910c5cc044a7e7dd58ba4640b5dfda89920c5cc01e3526c45cba4640
  bbox:
  - -112.197051
  - 45.455721
  - -112.196398
  - 45.455956
  index_anchor_offset_m: 5.11
---

# 94000138 — Rossiter, H. D., Building

115 S. Main St., Sheridan, Madison County, Montana.

Status **finished**. GERS `5d01b323-0235-49ae-94a4-2835e9bee1eb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000138.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- masonry commercial store building constructed of red brick in 1897
- large rectangular mass, one story in height with an elaborately pedimented and corbelled cornice
- primary facade faces to the west
- central recessed entry with large flanking display windows
- storefront features cast iron columns with Ionic capitals
- parapet is heavily ornamented with towering gable-capped pilasters, a central pediment, corbelled brickwork, and dentil courses

## Footprint mismatch

MAJOR: GERS footprint 49.1x13.7m merges historic store with east frame abutment and 1979 rear warehouse. Modeled historic store only, 13.7m wide x 36m deep from west facade; rear ~13m of polygon left empty. Do not scale model to full polygon.

## Gaps

- Sign lettering not reproduced (blank sign panels + blank round disc) per no-lettering rule.
- Historic depth 36m estimated from photo south-side proportion; exact original rear wall location not in text.
- South/north small high windows inferred (photo south wall mostly blank); interior balcony/tin ceiling not modeled.
- Heights by photo proportion vs 13.7m facade; Overture height 3.18m rejected (storefront/awning height only).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
