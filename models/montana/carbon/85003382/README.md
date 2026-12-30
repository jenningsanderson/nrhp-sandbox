---
nrhp_ref: '85003382'
nrhp_refs_all:
- '85003382'
name: Warila Boarding House and Sauna
state: montana
county: Carbon
county_slug: carbon
city: Red Lodge
address: 20 N. Haggin
gers_id: 2c558c2d-a17e-4245-ad8b-eb477e122a50
status: finished
publishable: true
held_reason: null
lon: -109.24470386666667
lat: 45.187655299999996
eave_height_m: 5.0
total_height_m: 8.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003382.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003382.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003382
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MERGED/OVERSIZED: Overture L-polygon 17.3x20.4m merges main house + sauna and likely
    carriage house/yard to the SE. Model places house in NW portion (9.3x11.6m) and sauna SE (8.3x6.6m)
    with a path gap per photos pp.1,3; SE polygon area beyond sauna (carriage/yard) left empty. Split
    is inferred, not surveyed.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/85003382.py
model_file: models/montana/carbon/models-by-gers/2c558c2d-a17e-4245-ad8b-eb477e122a50.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -109.24470386666667
  lat: 45.187655299999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000009000000bbd6dea7aa4f5bc0323d618907984640d218ada3aa4f5bc0f8a6e9b303984640088ecbb8a94f5bc0f8a6e9b303984640088ecbb8a94f5bc0a0c37c790198464033a31f0da74f5bc0a0c37c79019846401c615111a74f5bc086cb2a6c06984640d9c7afc4a84f5bc0c78ca669069846406e8786c5a84f5bc0323d618907984640bbd6dea7aa4f5bc0323d618907984640
  bbox:
  - -109.244791
  - 45.187545
  - -109.244571
  - 45.18773
  index_anchor_offset_m: 1.8
---

# 85003382 — Warila Boarding House and Sauna

20 N. Haggin, Red Lodge, Carbon County, Montana.

Status **finished**. GERS `2c558c2d-a17e-4245-ad8b-eb477e122a50`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85003382.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1 1/2 story wood frame building set on a high uncoursed stone foundation with a daylight basement
- cross axial plan, the gable roof forms two story bays on the north, west, and south facades
- gable roof covered with red asphalt shingles
- embrication in the gable ends, flared wall surfaces, return eaves
- square bay protrudes on the north facade, matched by a half-hexagonal bay on the south facade
- porches at the northwest and southwest corners, turned support columns and turned wooden balustrades

## Footprint mismatch

MERGED/OVERSIZED: Overture L-polygon 17.3x20.4m merges main house + sauna and likely carriage house/yard to the SE. Model places house in NW portion (9.3x11.6m) and sauna SE (8.3x6.6m) with a path gap per photos pp.1,3; SE polygon area beyond sauna (carriage/yard) left empty. Split is inferred, not surveyed.

## Gaps

- Carriage house at rear of lot (photo p.13 right) not modeled
- Scroll/spindle vergeboard and imbrication suggested with trim gable insets/discs, not true scrollwork geometry
- Sauna front windows modeled as original 2/2 sash; text notes later large aluminum sliding casements and vestibule
- Exact house/sauna split inside merged footprint inferred from photos pp.1,3; sauna size/position approximate
- Stone foundation uses accent material (no stone texture in palette)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
