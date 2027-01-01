---
nrhp_ref: '95001500'
name: Littlepage Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 219 N. Central Ave.
gers_id: 2a3f755f-ce40-482b-98f0-e535ac3f55bf
overture_version: 4
status: finished
held_reason: null
lon: -97.5077018
lat: 35.46937164
eave_height_m: 8.5
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001500.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001500.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001500
sculpt: sculpt.py
anchor:
  lon: -97.5077018
  lat: 35.46937164
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007ddcc8867f6058c0c839fb1411bc4140b471c45a7c6058c07a127de310bc41403de2a1397c6058c07cdfae4d19bc414095d97b4c7f6058c03447567e19bc41407ddcc8867f6058c0c839fb1411bc4140
  bbox:
  - -97.5077836
  - 35.4692654
  - -97.5075821
  - 35.469528
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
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

# 95001500 — Littlepage Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story dark-red brick Littlepage hotel/restaurant 1924 at Central/NE 2nd corner, ground restaurant/retail storefronts, second hotel windows, ceramic-tile parapet coping/chimney flues, rear two-story apartment connected by corridor (not main model), curved parapet/sign in photo.

## Match decision

Chosen GERS `2a3f755f-ce40-482b-98f0-e535ac3f55bf` v4, score 90.0, dist 0.0 m,
area 491.1 m², candidate name 'Stag Lounge', sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Top candidate with margin; form/address converge.
Anchor = footprint ring vertex-mean (-97.50770180, 35.46937164), never the NRHP point
(-97.50769573099996, 35.46941914400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.3×29.0 m block (u at -180°, front at +v), roof form per nomination/photo.
2. Openings/features: 6 front bays, 9 side bays, 2 floor(s), rect openings, centred entry.
3. Refinement: documented features (cornice,signband,chimneys); sign lettering not modelled.

Heights eave 8.5 m / total 9.4 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 95001500 Littlepage Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two-story dark-red brick Littlepage hotel/restaurant 1924 at Central/NE 2nd corner, ground restaurant/retail storefronts, second hotel windows, ceramic-tile parapet coping/chimney flues, rear two-story apartment connected by corridor (not main model), curved parapet/sign in photo. Model: 1. Massing: footprint-rooted 18.3×29.0 m block (u at -180°, front at +v), roof form per nomination/photo. 2. Openings/features: 6 front bays, 9 side bays, 2 floor(s), rect openings, centred entry. 3. Refinement: documented features (cornice,signband,chimneys); sign lettering not modelled. Match: score 90.0, dist 0.0 m, area 491.1 m², candidate name 'Stag Lounge', sources ['OpenStreetMap', 'Microsoft ML Buildings']. Top candidate with margin; form/address converge. Anchor = footprint ring vertex-mean (-97.50770180, 35.46937164), never the NRHP point (-97.50769573099996, 35.46941914400003). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
