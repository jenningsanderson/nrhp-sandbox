---
nrhp_ref: 85000476
name: Grace United Methodist Church
state: new-hampshire
county: cheshire
city: Keene
address: 34 Court St.
gers_id: 513e073b-07ae-4a61-8e80-2f8d3a231bc0
overture_version: 1
status: finished
held_reason: null
lon: -72.280102575
lat: 42.9350892
eave_height_m: 9.1
total_height_m: 45.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000476.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000476.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000476
sculpt: sculpt.py
anchor:
  lon: -72.280102575
  lat: 42.9350892
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dca16131ea1152c04dc68c4bb07745400432e0d1eb1152c01a3048fab47745407f411c35f01152c07511f0b5b177454021110995ee1152c0a7a73407ad774540dca16131ea1152c04dc68c4bb0774540
  bbox:
  - -72.2802861
  - 42.9349679
  - -72.279919
  - 42.9352105
publishable: true
footprint_problem: too-small
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000476 — Grace United Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: identity_held, awaiting independent judge. No judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

High Victorian Gothic brick church about 89x65ft on granite, axis east-west, asphalt broad roof, slate polychrome spire; east facade broad gable, three pointed-arch doorways (centre elevated 6 steps, rose window above), trefoil + three stained lancets + paired arched tower windows at second level, corbel-table cornice, turreted buttress with octagonal turret/faceted spire at aisle-nave juncture, square NE belltower with louvered belfry openings and octagonal spire to 150ft; south 6 bays, north 5 bays, buttresses/belt courses, eaves 30ft, six lucarnes each roof slope, rear organ projection + chimney. Photo 1 viewed: brick facade, tall spire right/NE, smaller turret left, rose/lancets, three arched doors.

## Match decision

REASSIGNED by exact name: REJECTED top 5a275e92 84.0m2 dist4.0m score36 and neighbouring 148-275m2 fragments at NRHP point as wrong/fragmented identity for an 89x65ft church; chosen 513e073b named 'Grace United Methodist Church' name-sim1.00, 428.5m2, 24.4x17.7m vs text 27.1x19.8m, dist291.9m (NRHP point appears offset). identity_held flagged for distance/point discrepancy despite exact-name convergence.
Chosen GERS `513e073b-07ae-4a61-8e80-2f8d3a231bc0` v1, score 25.0, dist 291.9 m, area 428.5 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-72.280102575, 42.9350892), never the NRHP point (-72.28382648699994, 42.93453651500005).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at 27°).
2. Openings/features: doors/windows/dormers/bays per text/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/railings/buttresses as documented.

Heights eave 9.1 m / total 45.7 m from nomination description and photo
proportion. Unseen elevations follow documented rhythm; inference flagged above.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 85000476 Grace United Methodist Church
Judge agent: 319c4a5d-81fa-4754-8bf3-9c615fc16828
Final scores: 4/3/4/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Footprint/model 24.4x17.7 m is undersize vs documented 89x65 ft; seek fuller footprint or note compression.
footprintProblem: too-small
Brick High Victorian Gothic massing, NE square tower with octagonal spire to ~150 ft, smaller SE turret, rose window and three pointed doors are recognizable.
East lancets, 6/5 side bays, buttresses, belt courses and six lucarnes per slope follow Section 7; belfry openings on only two faces weaken tower.
Spire cone overhangs its tower and side windows are uniformly double-stacked, simplifying aisle/clerestory rhythm.
Exact-name GERS strongly supports identity despite NRHP point offset; undersize footprint caps fit at 3.
