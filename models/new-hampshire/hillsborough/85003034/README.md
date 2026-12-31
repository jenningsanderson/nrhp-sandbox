---
nrhp_ref: 85003034
name: Weare Town House
state: new-hampshire
county: hillsborough
city: Weare
address: NH 114
gers_id: 48844ccb-ec32-41f7-a739-678822da7b72
overture_version: 2
status: finished
held_reason: null
lon: -71.730232325
lat: 43.095946999999995
eave_height_m: 6.8
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003034.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003034.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003034
sculpt: sculpt.py
anchor:
  lon: -71.730232325
  lat: 43.095946999999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f4e56091baee51c03944dc9c4a8c4540e099756bbeee51c07bdd7de9488c4540da9722afbdee51c000e2ae5e458c4540b94379d5b9ee51c0be480d12478c4540f4e56091baee51c03944dc9c4a8c4540
  bbox:
  - -71.7303723
  - 43.095867
  - -71.7300924
  - 43.096027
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

# 85003034 — Weare Town House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1837 Weare Town Hall/meetinghouse: 2-story white clapboard, ~40x60ft, gable front west facing NH114, granite foundation, 1-story 14x40ft flat-roof rear stage addition + 10x10ft boiler room; two-stage 12x12ft square tower from facade/gable, shiplap base with corner pilasters, obelisk finials + stick balustrade, open belfry with pointed-arch openings, taller needle pinnacles; facade two contiguous double doorways with 5-light transoms, 3 tall 20/15 second-story windows, sign board; side elevations tall double-hung windows and side doors. Photo 1 (west+south) viewed.

## Match decision

Chosen 48844ccb 246.8m2 score109.4 dist0 point-in-footprint, OSM name 'Weare Town Hall', 20.0x12.5m matching 60x40ft + additions. Confident. Identity: confident. Score 109.4, dist 0.0 m,
area 246.8 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.730232325, 43.095946999999995), never the NRHP point
(-71.73021583899998, 43.09598975100005).

## Model / stages / palette / heights

1. Massing: footprint-rooted volumes and roof/tower forms per nomination (u at 16.7°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/dormers/steps as documented; lettering not modelled.

Heights eave 6.8 m / total 14.6 m. Eave 6.8m/ridge 9.9m/total 14.6m to belfry pinnacles, from 2-story form, tower stages and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 85003034 Weare Town House
Judge agent: 9a88571b-4fcf-400b-b18a-a0aa1f555398
Final scores: 4/4/4/4/4 = 4.0
Verdict: PASS
Largest discrepancy: Add the 10x10 ft gable-roofed boiler room recessed from the north wall behind the stage addition.
footprintProblem: none

Named point-in-footprint match; 40x60 ft white clapboard hall, gable front west, granite foundation and flat-roof rear stage addition match dimensions in Section 7.
Two-stage square tower with shiplap base, stick balustrade, obelisk finials, open belfry with pointed-arch openings on four faces and needle pinnacles matches the photo silhouette.
Facade double doorways, three tall second-story windows, sign board and five-bay side rhythm with side doors are regular and correct.
Only the small boiler room and transom detail are missing.
