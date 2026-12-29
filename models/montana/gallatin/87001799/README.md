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
lon: -111.042607
lat: 45.6780409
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
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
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
