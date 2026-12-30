---
nrhp_ref: '90001212'
nrhp_refs_all:
- '90001212'
name: Emerson School
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 111 S. Grand Ave.
gers_id: af9a81af-c328-43b8-8c0f-498d423c316b
status: finished
publishable: true
held_reason: null
lon: -111.0409408142857
lat: 45.677772714285716
eave_height_m: 7.4
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001212.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001212.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001212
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
  footprint_mismatch: 'Footprint L-shape followed exactly; height override: parapet 9.0m/central gable
    11.2m inferred from photos vs Overture ML 7.4m.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90001212.py
model_file: models/montana/gallatin/models-by-gers/af9a81af-c328-43b8-8c0f-498d423c316b.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.0409408142857
  lat: 45.677772714285716
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 01030000000100000007000000135be619a0c25bc0308e80c0b9d646406006befd94c25bc0a7d887abb9d64640e98da4ee94c25bc052d1fd41c9d64640ec3b759ba6c25bc028806264c9d6464069b97da0a6c25bc0e36f7b82c4d646404f006a0fa0c25bc02a36e675c4d64640135be619a0c25bc0308e80c0b9d64640
  bbox:
  - -111.0414201
  - 45.6775412
  - -111.0403401
  - 45.678021
  index_anchor_offset_m: 21.43
---

# 90001212 — Emerson School

111 S. Grand Ave., Bozeman, Gallatin County, Montana.

Status **finished**. GERS `af9a81af-c328-43b8-8c0f-498d423c316b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001212.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Emerson School is a two-story brick building
- original portion of the building has a square floor plan, concrete foundation, a flat built-up roof with a smaller gable roof located directly in the center
- In 1939, a two-story wing was constructed on the west elevation
- exterior walls of the school are of raked, earth toned brick set in common bond
- Carved limestone was also used as coping for the slightly crenelated parapet, for belt courses at the second floor and first floor sill levels
- quoining surrounding the segmental arched entrances

## Footprint mismatch

Footprint L-shape followed exactly; height override: parapet 9.0m/central gable 11.2m inferred from photos vs Overture ML 7.4m.

## Gaps

- Height inferred from photo proportions; Overture ML 7.4m kept only as lower bound (flagged override).
- Central gable size/axis not visible in photos; sized over auditorium core per text, axis E-W assumed.
- Window counts on west/rear elevations inferred from grouped classroom windows on photographed facades; 1980s replacement sash simplified to tall grouped units.
- Annex roof: photo p.13 shows sloped roof band behind parapet; modelled low gable set back from parapet.
- Text p.7 continuation says 'east wing, built in 1939' contradicting p.1 'west elevation' + footprint annex on west; west followed.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
