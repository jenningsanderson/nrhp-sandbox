---
nrhp_ref: '98000913'
name: Nashville Post Office
state: arkansas
county: howard
city: Nashville
address: 220 N. Main St.
gers_id: 648e66c5-75b5-471e-b128-046d10c9ea56
overture_version: 5
status: finished
held_reason: null
lon: -93.84678392
lat: 33.9452998
eave_height_m: 5.0
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000913.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000913.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000913
sculpt: sculpt.py
anchor:
  lon: -93.84678392
  lat: 33.9452998
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000041779329307657c043cdebe3fcf840408e59f624307657c06a204c4002f940404b8c0a41337657c0111d024702f94040334a3c45337657c0eac9a1eafcf8404041779329307657c043cdebe3fcf84040
  bbox:
  - -93.8468793
  - 33.9452176
  - -93.8466885
  - 33.945382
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

# 98000913 — Nashville Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Nashville Post Office (1937-38): single-story blond brick Art Deco, flat roof, essentially square plan, projecting cornice + string course above fenestration, stepped recessed front fenestration; west front central single-leaf door + stairs/railings, single-pane transom window, flanking brick pilasters and two sets of 8/8 windows between pilasters, raised metal lettering band (not modelled); south 8/8, small 2/2, recessed panel, 2/2, two 8/8; east rear pair 8/8, loading dock with flat shed roof + door, brick chimney, pair 8/8; north four 8/8. Section 7 read in full.

## Match decision

Chosen GERS `648e66c5-75b5-471e-b128-046d10c9ea56` v5, score 38.9, dist 26.1 m,
area 316.9 m², sources OpenStreetMap, Microsoft ML Buildings.
score 38.9, dist 26.1 m, area 316.9 m2, exact name 'Nashville Post Office' (name-sim 1.00), 17.5x18.1 m square fits nomination; nearer 1310.6 m2 footprint rejected (far too large, unnamed). Identity confident by name+size convergence despite point offset.
Anchor = footprint ring vertex-mean (-93.84678392, 33.94529980), never the NRHP point
(-93.84641029599999, 33.945420984000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.5×18.1 m frame (u at -0.3°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: porch/chimney/bands/signage/identity features as documented.

Heights eave 5.0 m / total 5.6 m from nomination form and photo
proportion. Palette wall [0.78, 0.66, 0.5, 1], roof [0.42, 0.4, 0.38, 1], accent [0.3, 0.28, 0.25, 1], texture brick.
Gaps/inference: Lettering/cornerstone/ramp not modelled; dock extent approximate. Mapillary not used — NPS text/photo pages sufficient.

## Judge reviews

# Judge — 98000913 Nashville Post Office

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 + embedded/B&W photo pages from sculptor cache (Photos PDF placeholder where noted in README); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with sculpt.py/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: raised metal lettering, cornerstone and ramp are omitted and dock extent is approximate
footprintProblem: none

Identity: confident by exact name + square size despite 26.1 m point offset, 648e66c5-75b5-471e-b128-046d10c9ea56.

Critique: Square single-storey blond-brick Art Deco block, flat roof, projecting cornice/string course, west pilastered front with central door/transom and paired 8/8 windows, detailed side/rear fenestration, rear dock and chimney match Section 7 closely. Regression/detail: openings regular and counted per elevation, no invented dormers; signage band honestly blank.
