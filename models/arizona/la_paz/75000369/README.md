---
nrhp_ref: '75000369'
name: Parker Jail
state: arizona
county: la_paz
city: Parker
address: N side of Agency Rd. in Pop Harvey Park
gers_id: 452c4fdd-f0ff-4c4d-aa0c-58a8d88b758b
overture_version: 1
status: finished
held_reason: null
lon: -114.29499193
lat: 34.14850562
eave_height_m: 3.4
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000369.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000369.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000369
sculpt: sculpt.py
anchor:
  lon: -114.29499193
  lat: 34.14850562
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003995b146e2925cc0c9b2bb9b02134140ece3fca8e1925cc006bd378600134140a5f5b704e0925cc0a652a2db01134140bd06d8a2e0925cc0d4884ff0031341403995b146e2925cc0c9b2bb9b02134140
  bbox:
  - -114.2950608
  - 34.1484535
  - -114.294923
  - 34.1485577
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 2f7fa391-ab15-431a-bc75-2260fba9de14
  judge_agent: 2fbceb75-052c-4080-ac0a-11f4cd2650c8
  fix_agent: 37bbdf27-c7c8-42b9-a64e-8d93eda2f7b0
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000369 — Parker Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1914 cement-block jail 24x30 ft, two cells + office, blocks moulded to resemble rough stone, gabled-hip wood-shingle roof, barred cell windows (two per cell), three office windows, plain lintels, one cement step to only door, originally grey (white paint 1940s). Photo viewed.

## Match decision

Chosen GERS `452c4fdd-f0ff-4c4d-aa0c-58a8d88b758b` v1, score 38.9, dist 1.1 m,
area 80.4 m², sources OpenStreetMap. score 38.9, dist 1.1 m, area 80.4 m2, margin 17.9; footprint 10.3x7.8 m fits documented 9.1x7.3 m. Identity high.
Anchor = footprint ring vertex-mean (-114.29499193, 34.14850562), never the NRHP point
(-114.29497574099997, 34.14856221500003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.6×7.6 m block on footprint axes (u at 26.0°,
   centre offset 0,0 m), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapets, chimneys, porch/belfry/vigas/steps as documented;
   lettering/signage text not modelled.

Heights eave 3.4 m / total 5.2 m from nomination form, documented
dimensions and photo proportion. Wall [0.78, 0.76, 0.72, 1], roof [0.32, 0.27, 0.24, 1], accent [0.22, 0.22, 0.24, 1],
texture ashlar. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 75000369 Parker Jail

Independent judge (did not sculpt this model). Compared candidate.gltf render and sculpt.py against nomination Section 7 text and Photos PDF images in cache-az1-0, plus README match decision. Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Cell/office window distribution is inferred (8 windows modelled vs 4 barred cell + 3 office documented) and barred cell windows are not differentiated
footprintProblem: none

24x30 ft cement-block block, gabled-hip shingle roof, single door with one step, plain lintels/band and light grey-white rough-stone-block palette match text and photo; small chimney is visible in the photo. Openings are regular but their per-elevation assignment is not documented. Footprint 10.3x7.8 m fits the documented plan well.

Regression/detail check: window regularity, silhouette details (belfry/spire, signage lettering not modelled, chimneys, dormers, cresting/vigas as applicable) checked against NPS text/photos above; complexity without evidence is flagged where present.
