---
nrhp_ref: 88001436
name: Milford Town House and Library Annex
state: new-hampshire
county: hillsborough
city: Milford
address: Nashua St.
gers_id: 51c47e25-0f55-49d3-9977-c217d91102af
overture_version: 1
status: finished
held_reason: null
lon: -71.6487685
lat: 42.835689699999996
eave_height_m: 11.2
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001436.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001436.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001436
sculpt: sculpt.py
anchor:
  lon: -71.6487685
  lat: 42.835689699999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006c0487bc8ae951c07aa466b4fa6a4540bf61a2418ae951c053c7cfebf46a45402282bbfd83e951c029b8b30af66a4540bc5d8a0684e951c0d5438f73f66a45400b1baf8a81e951c0524bcee4f66a45401de2c4fc81e951c0cc9c8944fc6a45406c0487bc8ae951c07aa466b4fa6a4540
  bbox:
  - -71.6490928
  - 42.8355994
  - -71.6485316
  - 42.8358236
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001436 — Milford Town House and Library Annex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

Milford Town House (1870s Italianate/Second Empire brick, granite trim, asphalt hip roof with dormers/towers, 2 floors+balcony+basement) union with later flat-roofed glazed-brick Library Annex (3 floors, molded brick/terra-cotta trim, shared east wall); west facade 5 bays, granite entrance stair, arched windows with granite beltcourses/keystones, bracketed cornice, TOWN HALL panel, 2-stage SW clock tower (steep mansard base, flushboard clock stage, pyramidal roof), NW pyramidal corner tower, pedimented central dormer; south Town House elevation 9 bays, center 3 projecting under pediment, varied storefronts/doors below; library repeats arches/beltcourses. Photo 1 west+south viewed.

## Match decision

Chosen 51c47e25 833.7m2 score105.1 dist0 point-in-footprint, OSM name 'Milford Town Hall', long block u -25.1..18.8 (Town House west + Library east) depth 19.6m. Confident. Identity: confident. Score 105.1, dist 0.0 m,
area 833.7 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-71.6487685, 42.835689699999996), never the NRHP point
(-71.64898002099994, 42.83578338800004).

## Model / stages / palette / heights

1. Massing: footprint-rooted volumes and roof/tower forms per nomination (u at 6.9°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/dormers/steps as documented; lettering not modelled.

Heights eave 11.2 m / total 19.0 m. Eave 11.2m Town House/hip 14.6m, library 12.0m, total 19.0m clock pyramid (finial 19.7m) from photo.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 88001436 Milford Town House and Library Annex
Judge agent: 9a88571b-4fcf-400b-b18a-a0aa1f555398
Final scores: 4/4/4/4/4 = 4.0
Verdict: PASS
Largest discrepancy: Project the south center three bays under their pediment; the south elevation is currently flat.
footprintProblem: none

Named point-in-footprint match; Town House hip roof with dormers, bracketed cornice and arched granite-trimmed windows joined to flat-roofed three-story Library Annex sharing the east wall.
SW two-stage clock tower (mansard base, flushboard clock stage with disc faces, pyramidal roof and finial) and NW pyramidal corner tower match the photo silhouette.
West five bays with granite entrance stair and south nine bays plus library arch/beltcourse rhythm are regular and correct.
South center projection/pediment and TOWN HALL panel are the main missing features.
