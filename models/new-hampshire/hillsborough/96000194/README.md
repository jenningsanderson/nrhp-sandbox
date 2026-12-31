---
nrhp_ref: 96000194
name: Peterborough Town House
state: new-hampshire
county: hillsborough
city: Peterborough
address: 1 Grove St.
gers_id: 25208a81-1cdb-4731-9efb-8cd9f90583f0
overture_version: 2
status: finished
lon: -71.950736375
lat: 42.8774912
eave_height_m: 11.4
total_height_m: 17.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000194.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000194.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000194
sculpt: sculpt.py
anchor:
  lon: -71.950736375
  lat: 42.8774912
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e07ab9f4d4fc51c06a6798da52704540544e2091dbfc51c03fdc7af25570454012143fc6dcfc51c0b31fce6850704540d4e06c29d6fc51c0deaaeb504d704540e07ab9f4d4fc51c06a6798da52704540
  bbox:
  - -71.950975
  - 42.8773595
  - -71.9504978
  - 42.8776229
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000194 — Peterborough Town House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1918 Colonial Revival rectangular brick town house slate gable roof, ground floor raised basement stone beltcourse, east front 5 bays: 5 round-headed openings, 3 central double doors fanlights, outer multi-pane windows keystones; upper fluted Corinthian pilasters 6, central 3 bays 8/12 + 28/28 fanlight sash, corner niches, triangular pediment brick tympanum round window dentils/modillions, octagonal lantern square quoin base on ridge; north side 7 bays, 5x 28/28 fanlight + 4/4 below, blind end panels, 12/12 below beltcourse; south similar.

## Match decision

confident: point-in-footprint, score 111.1, Overture name 'Peterborough Town Hall'. Chosen GERS `25208a81-1cdb-4731-9efb-8cd9f90583f0` v2, score 111.1,
dist 0.0 m, area 668.6 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.950736375, 42.877491200), never the NRHP
point (-71.95072111399998, 42.877424888000064).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at -17.5°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys/dormers, porch/steps, parapets as documented; lettering not modelled.

Heights eave 11.4 m / total 17.6 m. Eave 11.4/total 17.6m lantern: raised basement + tall hall + pediment/lantern photo; Overture height 9.9m underestimates pediment.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 96000194 Peterborough Town House
Judge agent: separate judge (0db914d1-74fc-45a4-a69a-e93bf23dbe0f)
Final scores: 3/4/4/4/5 = 4.00
Verdict: PASS
Largest discrepancy: Ridge lantern is a squat cone; rebuild as the tall octagonal lantern on its square quoin base shown in photos.
footprintProblem: none
Rectangular brick block, slate gable/pediment and raised-basement beltcourse match; lantern silhouette is undersized.
East five round-headed bays, three central doors, upper fanlight sash and side blind end panels are well captured.
Six front Corinthian pilasters, side pilasters, brackets and pediment round window present; corner niches omitted.
Point-in-footprint named match; 34.6x19.6 m block matches the 668.6 m2 footprint closely.
