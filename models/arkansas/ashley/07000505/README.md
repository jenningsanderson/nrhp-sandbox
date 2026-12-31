---
nrhp_ref: '07000505'
name: Parkdale Methodist Church
state: arkansas
county: ashley
city: Parkdale
address: S. Church St.
gers_id: 5edba0ea-c871-42ea-8440-9696142c15c0
overture_version: 4
status: finished
held_reason: null
lon: -91.54955445
lat: 33.1199225
eave_height_m: 5.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000505.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000505.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000505
sculpt: sculpt.py
anchor:
  lon: -91.54955445
  lat: 33.1199225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000091d9b42de356c08c59e5f8578f4040673744262ae356c00faecacf578f4040857e01182ae356c06c34ca445b8f40401ed896a62de356c0e9dfe46d5b8f40400091d9b42de356c08c59e5f8578f4040
  bbox:
  - -91.5496647
  - 33.1198673
  - -91.5494442
  - 33.1199777
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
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

# 07000505 — Parkdale Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence

1926 gable-roofed Plain-Traditional/Classical church, rubble-faced and smooth concrete block, full basement; east front recessed porch up eleven concrete steps, two smooth Tuscan columns with concrete lintel, double-leaf doors, stuccoed gable with centered twenty-light window, basement door under steps flanked by casements; north/south elevations four lancet stained-glass sanctuary windows, basement six-beside-six casements, recessed corners, shed-roofed cinderblock NW addition; rear west door/stoop. Section 7 read; photo pages viewed.

## Match decision

Chosen GERS `5edba0ea-c871-42ea-8440-9696142c15c0` v4, score 34.6, dist 5.4 m,
area 236.2 m², sources Microsoft ML Buildings.
score 34.6, dist 5.4 m, area 236.2 m2, margin 15.1; 20.6x12.2 m rectangle, east gable front to Church St fits. Identity confident.
Anchor = footprint ring vertex-mean (-91.54955445, 33.1199225), never the NRHP point
(-91.54959849599999, 33.12002511900005).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses per nomination plan (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows and identity features per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimney/signage detail as documented.

Heights eave 5.4 m / total 8.2 m from nomination form and
photo proportion. Palette wall [0.72, 0.68, 0.6, 1], roof [0.3, 0.28, 0.27, 1], accent [0.25, 0.35, 0.55, 1],
texture ashlar. Gaps/inference: Recessed corners and NW addition simplified; stained glass as solid accent panels.

## Judge reviews

# Judge — 07000505 (Ashley County, Arkansas)

Independent judge (ar-ashley-judge), separate from sculptor. Compared candidate.gltf render and sculpt.py/README against nomination Section 7 and photo plates in cache-ashley-a/cache-ashley-b (not-digitized cases noted). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Wall texture is not shown by the flat render script, so materials judged from palette/texture in sculpt.py.

Scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: recessed east porch is represented by projecting columns/lintel/steps rather than a truly recessed porch, and stained-glass lancets are solid accent panels
footprintProblem: none

Rectangular raised-basement block, east gable front, twenty-light gable window, double doors, basement door/casements, four lancets per side and Tuscan columns/steps all match nomination and photo; footprint rectangle fits well. Concrete-block/ashlar palette is plausible though rubble-vs-smooth block contrast is not differentiated and NW shed addition is approximate. Regression/detail: regular lancet/basement rhythm, no spurious dormers/chimneys/signage; porch silhouette is the main simplification.
