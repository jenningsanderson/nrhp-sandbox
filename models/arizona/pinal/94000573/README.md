---
nrhp_ref: '94000573'
name: First Presbyterian Church of Florence
state: arizona
county: pinal
city: Florence
address: 225 E. Butte Ave.
gers_id: f15d8752-31bf-45a5-b85c-d140aa28c98e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.3850538
lat: 33.0309632
eave_height_m: 6.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000573.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000573.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000573
sculpt: sculpt.py
anchor:
  lon: -111.3850538
  lat: 33.0309632
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b1b096f1a5d85bc0d73b9281f28340402fc44549a3d85bc0a284f46ff2834040c46c1338a3d85bc0c28476f3f98340402fec1ffaa4d85bc0e5fe34fff98340404029ffffa4d85bc08d919158f7834040589643e6a5d85bc09fce705ef7834040b1b096f1a5d85bc0d73b9281f2834040
  bbox:
  - -111.3851284
  - 33.0308361
  - -111.3849621
  - 33.0310668
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000573 — First Presbyterian Church of Florence

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix; judge stage-3 scores in JUDGE.md, no final scores claimed.

## Evidence

1931 Spanish Colonial Revival church, Section 7 + photos: red common brick, mission tile roof, approx 80 ft N-S, nave 32 ft wide, south single-story wings 60 ft wide, bell tower west side 12 ft square, walls 31 ft high, open belfry with wood balusters and tile roof, buttressed sanctuary side walls with 8-ft bays, semicircular arched main entry with white tile cross in tympanum, circular stained-glass rose window above, pent tile roofs over wing parapets, two chimneys.

## Match decision

Chosen GERS `f15d8752-31bf-45a5-b85c-d140aa28c98e` v4, score 32.0, dist 8.0 m,
area 338 m², sources Microsoft ML Buildings, margin 22.3 over next
candidate (score 9.7, 150 m²).
awaiting judge; identity assumptive - score 32.0, nearest 8.0m, margin 22.3, size/form converge with Section 7 dimensions. Anchor = footprint ring vertex-mean (-111.3850538, 33.0309632), never the NRHP point
(-111.38521112299998, 33.03098923700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-rectangles on footprint axes (u at 89.1°,
   modelled extent 25.3×15.2 m, front -u), roof form per evidence;
   cross-gables kept as intersecting gables where documented.
2. Openings/features: bay rhythm, doors and windows on the modelled walls
   (never bounding-box walls), porch/veranda attached to its wall where documented.
3. Refinement: documented defining features (porch piers/columns, tower, sign
   band, awnings, chimneys/dormers only where evidenced), bands and steps.

Palette wall [0.6, 0.32, 0.26, 1] / roof [0.7, 0.36, 0.24, 1] / accent [0.9, 0.85, 0.76, 1], texture brick,
from the documented materials above (not generic tan). Heights eave 6.0 m /
total 9.0 m from nomination form, photo proportion and Overture height
6.492897033691406. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos (inventory form in the
Photos PDF where Text is not digitized) were sufficient.
5. Stage-5 fix (az4-3, addressing judge largest discrepancy): saturated red common-brick walls, dark glass accent, enlarged semicircular arched entry + rose window + tile cross on front, dense arched bays with buttresses both sides, open belfry all faces. Regression check vs stage-3: openings regular and on modelled walls only, no added complexity without evidence; documented features retained/enlarged, overscale merged mass removed where flagged.

## Judge reviews

# Judge review — 94000573 First Presbyterian Church of Florence

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7/description + Photos PDF from cache-az4-3, candidate.gltf render via pipeline/render_gltf_png.py, README evidence/match decision and sculpt.py feature calls. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/2/3/2/3 = 2.60
Verdict: HELD
Largest discrepancy: walls render tan, not red common brick, and semicircular arched entry with rose window above is not legible on the front
footprintProblem: none

## Critique
Bell tower with pyramidal tile cap, tile roofs, buttressed side walls and lower south wings are present, and footprint 338 m2 converges with Section 7 dimensions (assumptive identity, score 32.0/8.0 m, margin 22.3). Nave roof reads hip-like rather than gabled, open belfry balusters/white-tile cross absent, openings sparse.

## Regression / detail check
Side openings regular in code; silhouette tower correct, rose/arch detail missing, chimneys token, no signage expected.

## Re-judge stage-5 (separate critical judge, batch B)

Judge did not sculpt/fix this model. Evidence: nomination Section 7/inventory form + photos from cache-az4-2/cache-az4-3 (Text not digitized where stated in README), candidate.gltf render (= rounds/stage-5.gltf, hash-verified) compared with rounds/stage-3.gltf, README palette/match record. Renderer is tan/texture-blind, so materials scored from palette/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: nave roof reads hip-like rather than gabled and semicircular arched entry with rose window/white-tile cross is mangled/small; open belfry balusters not legible
footprintProblem: none

### Critique
Bell tower with tile cap, tile roofs, buttressed side walls, lower south wings, denser arched bays and red common-brick palette in README (renderer tan/texture-blind) match Section 7/photo in kind. Footprint 338 m2 converges with dimensions (assumptive identity score 32.0/8.0 m, margin 22.3), capped at 3.

### Regression / detail check
Regression/detail: entry/rose/buttresses enlarged and openings regularised vs stage-3, no evidenced deletion. Rose/arch detail mangled, chimneys token; no signage/dormer expected, no black bands.
