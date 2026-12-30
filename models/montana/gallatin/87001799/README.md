---
nrhp_ref: '87001799'
nrhp_refs_all:
- '87001799'
name: Bridger Arms Apartments
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 103--111 S. Fourth Ave.
gers_id: ff843e28-0f3d-4783-92c4-500d624390d8
status: finished
publishable: true
held_reason: null
lon: -111.042653388
lat: 45.678029652000006
eave_height_m: 7.9
total_height_m: 8.72
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001799.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001799.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001799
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
  footprint_mismatch: 'Minor: detailed OSM footprint is a comb plan (straight east front, five west rear
    wings with light courts, 45.6m N-S) while the NRHP text says ''rectangular plan''; model follows the
    footprint. East front justified by photo caption ''looking SW'' (camera NE) and the straight east
    edge.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001799.py
model_file: models/montana/gallatin/models-by-gers/ff843e28-0f3d-4783-92c4-500d624390d8.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.042653388
  lat: 45.678029652000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 01030000000100000019000000e8db82a5bac25bc0e4a3c519c3d64640b98ecc7eb8c25bc0ba241818c3d6464007712f7ab8c25bc036e7e099d0d64640be2ec37fbac25bc060668e9bd0d64640be2ec37fbac25bc08aa3bca0cfd64640d0c42a94bbc25bc01f6393a1cfd646409a249694bbc25bc01ff30181ced6464041c8c38cbac25bc01ff30181ced646400c282f8dbac25bc0c14c254dcdd64640b2666490bbc25bc0550cfc4dcdd646407cc6cf90bbc25bc05c4535dbcbd646407d845094bac25bc0c7855edacbd6464047e4bb94bac25bc0b6d8edb3cad646408e1ab8a8bbc25bc04b98c4b4cad64640597a23a9bbc25bc093c08b63c9d64640a603fe95bac25bc0fe00b562c9d646403bc3d496bac25bc064703903c8d6464029df7d9fbbc25bc0f92f1004c8d64640f33ee99fbbc25bc0e8267b95c6d64640f4fc69a3bac25bc05367a494c6d64640be5cd5a3bac25bc024a188a0c5d64640e11813acbbc25bc0b9605fa1c5d6464076d8e9acbbc25bc0e3e54416c4d646401e7c17a5bac25bc04e266e15c4d64640e8db82a5bac25bc0e4a3c519c3d64640
  bbox:
  - -111.0427048
  - 45.6778288
  - -111.0425096
  - 45.6782412
  index_anchor_offset_m: 3.82
---

# 87001799 — Bridger Arms Apartments

103--111 S. Fourth Ave., Bozeman, Gallatin County, Montana.

Status **finished**. GERS `ff843e28-0f3d-4783-92c4-500d624390d8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001799.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- This two-story apartment building has a rectangular plan
- five pairs of 9-light wooden entrance doors with arched 6-light transoms across the front facade
- Cast iron porch lanterns flank each pair of entrance doors
- brick construction rests on a concrete foundation and has a flat roof
- molded frieze with dentils
- parapet features colored, decorative, arched brick piers over each entrance and is finished with concrete coping

## Footprint mismatch

Minor: detailed OSM footprint is a comb plan (straight east front, five west rear wings with light courts, 45.6m N-S) while the NRHP text says 'rectangular plan'; model follows the footprint. East front justified by photo caption 'looking SW' (camera NE) and the straight east edge.

## Gaps

- Entrance/window bay rhythm aligned to the five west wing centres; exact window count between entrances inferred from photo p.1.
- West court/wing fenestration inferred (no rear photo).
- Parapet piers to 8.72m by photo proportion; parapet 7.9m is USGS lidar via Overture.
- Garage/incinerator outbuildings mentioned in text not modeled / not in footprint.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
