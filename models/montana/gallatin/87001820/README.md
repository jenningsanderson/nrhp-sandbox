---
nrhp_ref: '87001820'
nrhp_refs_all:
- '87001820'
name: First Presbyterian Church
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 26 W. Babcock
gers_id: 9cfe6250-59b7-49cd-b30f-4126c6e14954
status: finished
publishable: true
held_reason: null
lon: -111.03819355555555
lat: 45.678027433333334
eave_height_m: 8.46
total_height_m: 17.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001820.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001820.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001820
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
  footprint_mismatch: 'Minor: footprint envelope fits church+1954 east addition; internal nave/transept/tower
    boundaries interpreted from footprint notches, text cross-axial plan and photo looking SE.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001820.py
model_file: models/montana/gallatin/models-by-gers/9cfe6250-59b7-49cd-b30f-4126c6e14954.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.03819355555555
  lat: 45.678027433333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 01030000000100000009000000421a5fc573c25bc0b57691f8cbd64640be07f9ea74c25bc0dff53efacbd64640120654ee74c25bc0ac6aee8dc6d6464073aa6ba370c25bc02fede588c6d646403d0ad7a370c25bc0fa21db9ec5d646407bbe66b96cc25bc01264a99ac5d64640930035b56cc25bc0cd28f114cdd64640ad5a88c473c25bc008e57d1ccdd64640421a5fc573c25bc0b57691f8cbd64640
  bbox:
  - -111.0383869
  - 45.6779054
  - -111.037885
  - 45.6781345
  index_anchor_offset_m: 4.62
---

# 87001820 — First Presbyterian Church

26 W. Babcock, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `9cfe6250-59b7-49cd-b30f-4126c6e14954`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001820.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- cross axial plan with a square entry-bell tower at the corner, which has a flat roof and a crenelated parapet
- two offset front entrances, one set within a cut sandstone Gothic arched entry and the other at the south end
- enormous stained glass windows of the primary facade are also set in heavy, wooden tracery of lancet arches
- brick bearing wall construction rests on a high sandstone foundation
- gable roof is covered with red clay tile and is perpendicular to the street
- small one-story, flat roofed brick addition has been built to the rear (east) of the church

## Footprint mismatch

Minor: footprint envelope fits church+1954 east addition; internal nave/transept/tower boundaries interpreted from footprint notches, text cross-axial plan and photo looking SE.

## Gaps

- Tower/transept/addition split of footprint is interpretation; no dimensioned plan in nomination.
- South and east elevations unseen in single photo; lancet rhythm inferred from text.
- Stained-glass tracery simplified to lancet geometry with center mullion; plexiglass storm windows not modeled.
- Tower height by photo proportion, not measured; Overture 8.46m taken as nave eave.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
