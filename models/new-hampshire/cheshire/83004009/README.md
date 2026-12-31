---
nrhp_ref: 83004009
name: Asbury United Methodist Church
state: new-hampshire
county: cheshire
city: Chesterfield
address: NH 63
gers_id: 6d84f992-26bf-4df7-a30b-28dabf5caa36
overture_version: 2
status: finished
held_reason: null
lon: -72.4701325
lat: 42.8882
eave_height_m: 7.0
total_height_m: 15.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004009.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004009.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004009
sculpt: sculpt.py
anchor:
  lon: -72.4701325
  lat: 42.8882
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000badbf5d2141e52c0367689eaad7145405516855d141e52c0d4d17135b2714540f9484a7a181e52c06fd8b628b37145405e0ebbef181e52c0d07cceddae714540badbf5d2141e52c0367689eaad714540
  bbox:
  - -72.470272
  - 42.88812
  - -72.469993
  - 42.88828
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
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

# 83004009 — Asbury United Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; confident (score>=34, 3.2m, church-form). No judge scores claimed; awaiting independent judge.

## Evidence (Section 7/inventory description read; Photos PDF viewed)

Section 7 + Photo 1 viewed: wood-frame Greek Revival church, NW gable facade as tetrastyle Doric portico (four pilasters, entablature, closed pediment with two square windows), two outer doorways with gallery 8/8 windows above and central window, full-width porch with lattice below/balustrade/central steps, slate gable roof, two-stage tower at front of ridge (clapboard lower stage, flat-roofed belfry lattice openings, weathervane; original third-stage drum/dome removed 1962), three large 20/20 side windows each side, blank shingled rear, one brick stove chimney near rear north slope.

## Match decision

Chosen 6d84f992 v2 score36.8 dist3.2 area299.7: 20.7x14.7m rectangle, long axis ESE from NW facade, vs nomination ~58ft deep plus porch. REJECTED 11a68be4/74582b02 smaller northern buildings by size/distance. Confident.
Chosen GERS `6d84f992-26bf-4df7-a30b-28dabf5caa36` v2, score 36.8, dist 3.2 m,
area 299.7 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.4701325, 42.8882), never the NRHP point
(-72.47008936899994, 42.88829121400005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -9.0°),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters, chimneys, porch/steps/rails as
   documented; lettering not modelled.

Heights eave 7.0 m / total 15.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 83004009 Asbury United Methodist Church
Judge agent: separate judge 7fc15b46-73a7-4bbb-91cb-98a226a1574b
Scores: M/O/F/Mat/FP = 4/4/4/4/3 = 3.80
Final scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Slim the 14.7x20.8m model toward the documented 42x58ft plus porch and make belfry lattice read as openings, not a solid core.
footprintProblem: none
Section 7/photo: wood Greek Revival church, NW tetrastyle Doric facade, two doors/gallery windows, central window, two pediment windows, full-width porch, slate gable, two-stage tower/weathervane, three large 20/20 side windows, blank rear, rear stove chimney. Model includes essentially all of these with regular openings. Belfry lattice is a dark solid core and overall plan is somewhat oversize versus 42x58ft. White clapboard/slate palette matches. Confident 3.2m church-form match; footprint 3 for size inflation.
Regression/detail pass: window regularity and silhouette details (chimneys, dormers, tower/pergola/gambrel/Mansard as applicable) checked against NPS text/photos; identity scrutiny applied to assumptive matches flagged in README.
