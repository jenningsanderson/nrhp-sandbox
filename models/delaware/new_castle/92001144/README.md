---
nrhp_ref: '92001144'
name: Cloud, Abner, House
state: delaware
county: new_castle
city: Wilmington
address: 14 Ravine Rd., Brandywine Hundred
gers_id: ba389a63-0802-405d-acc5-e067ac545882
overture_version: 2
status: finished
lon: -75.47976455
lat: 39.814951433333334
eave_height_m: 6.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001144.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001144.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001144
anchor:
  lon: -75.47976455
  lat: 39.814951433333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001bf16437b3de52c0951a907351e843406e032d13b4de52c0350c1f1153e8434008605edbb6de52c0c54840964fe84340cd052e8fb5de52c079419f234de84340c2042450b3de52c0b99a86f24fe8434074acf7c0b3de52c066b098c750e843401bf16437b3de52c0951a907351e84340
  bbox:
  - -75.4799107
  - 39.8148541
  - -75.4796885
  - 39.815035
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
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

# 92001144 — Cloud, Abner, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

'L-shape stone, vernacular Federal style dwelling' ca.1822: two-story side-gable double-pile main section, two-story original kitchen wing on north endwall with facade recessed (depth little more than half main), one-story 20th-c. modern kitchen wing beyond; screened shed porch in recess. Uncoursed fieldstone, wood-shingle gables, interior brick chimneys at south endwall and kitchen ridge, box cornice. Main facade 3 bays: 9/9 first, 9/6 second, side-hall 8-panel door with semicircular fanlight + gabled hood on Doric columns. Photo p.1 facade viewed (main left, kitchen centre, modern right). Contributing outbuilding/shed not modelled.

MATCH: Top candidate chosen: exact name 'Abner Cloud House', point-in-footprint. Footprint rectangle includes screened porch in the recess; main/kitchen split at u=-2 and modern wing at u=3.9 inferred from photo proportions (labelled).

Identity confidence: confident — exact name + point-in-footprint. Chosen GERS ba389a63-0802-405d-acc5-e067ac545882 v2,
score 106.2, dist 0.0 m, area 188.8 m2,
Overture height 5.712172508239746, name 'Abner Cloud House', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.65 'Abner Cloud House'"].
NRHP point [-75.47982523199994, 39.81488766000007] (never the anchor).
Anchor = footprint ring vertex-mean (-75.47976455, 39.814951433333334), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   cornices/chimneys/porches as documented; lettering not modelled.

Heights: eave 6.2 m, total 9.8 m. Main eave 6.2/ridge 9.0, kitchen eave 5.6/ridge 8.0, chimneys 9.8 m from 9.5-ft first-floor ceilings (text) + photo; Overture height 5.71 m below ridge.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled above and in the sculpt.py docstring.

## Judge reviews

# Judge NJ35 — 92001144

Final scores: 4.0/3.5/3.5/3.5/4.0 = 3.70
Verdict: PASS
Largest discrepancy: Screened recess porch modelled open on posts, and regular ashlar texture stands in for uncoursed fieldstone.
footprintProblem: none

Massing/roof 4.0: two-story side-gable main, recessed two-story kitchen wing and one-story modern wing match photo/text proportions and stepped ridges. Openings/bays 3.5: three-bay main facade with side-hall arched door, kitchen two bays, south endwall/attic and rear openings broadly correct; south first floor has two windows vs three described. Features 3.5: gabled door hood on columns, porch posts, box-cornice bands and both ridge chimneys present; screened porch is unscreened and fanlight is only an arch. Materials/color 3.5: WALL grey-tan [0.62,0.60,0.55] and brown-grey wood-shingle ROOF [0.42,0.36,0.30] plausible, modern wing in light trim for white stucco, but ashlar texture is too regular for uncoursed fieldstone and chimneys use wall not brick (palette scored, not render). Footprint fit 4.0: exact-name, point-in-footprint; rectangle includes recess porch and inferred section splits are labelled. Identity confidence: confident - 'Abner Cloud House' name plus point-in-footprint.
Identity: confident
