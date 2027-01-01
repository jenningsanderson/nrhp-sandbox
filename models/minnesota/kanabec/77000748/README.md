---
nrhp_ref: '77000748'
name: Kanabec County Courthouse
state: minnesota
county: kanabec
city: Mora
address: 18 N. Vine St.
gers_id: d4fe28bb-5aa6-4a36-8db0-df646df01e35
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.1, verdict HELD); ships with quality noted,
  iteration continues; complex footprint whole modern courthouse complex; judge leaveOffMap
  detached addition
lon: -93.29325016
lat: 45.87728513
eave_height_m: 9.2
total_height_m: 18.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000748.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000748.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000748
sculpt: sculpt.py
anchor:
  lon: -93.29325016
  lat: 45.87728513
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000170000007e4b4a8bc45257c04172214553f0464060ed8387c45257c0356e7bcc51f04640f0749dfccc5257c0e2410ea551f04640c1d9f7f2cc5257c09740a5a54df04640c1ae8108cc5257c07ffed6a94df04640af71a202cc5257c0b6792d324bf04640e269430fc65257c0e52bdc4d4bf0464053af5b04c65257c0dc33a6bb46f0464029417fa1c75257c0a07719b446f04640cf262c96c75257c0435376fa41f04640c1745ab7c15257c0de454e1542f0464085cfd6c1c15257c09411178046f046408a7269fcc25257c083d4377a46f046403d900601c35257c0999a046f48f04640c59e8724c45257c01c1dfc6948f04640015b142cc45257c0b603649e4bf046405cc6f253c15257c003fdcfab4bf0464068e7d951c15257c0152642d94af04640864bd8c8bf5257c051e2cee04af04640b0ca85cabf5257c0b0d062844bf04640abce6a81bd5257c03f8b4a8f4bf046400a05b694bd5257c0eda1d86553f046407e4b4a8bc45257c04172214553f04640
  bbox:
  - -93.2937614
  - 45.8770135
  - -93.2928165
  - 45.8775451
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.1
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 1.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.1, verdict HELD); ships with quality noted,
    iteration continues; complex footprint whole modern courthouse complex; judge
    leaveOffMap detached addition
  sculptor_agent: 3a7b7c8e-76aa-44ba-a64b-f5df94ceb460
  judge_agent: b07b229b-cf9f-406c-9d57-f13fcc00b429
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000748 — Kanabec County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1894 Romanesque Revival, buff brick, sandstone (brown) trim, rubble stone foundation, SE corner Maple/Vine, principal facade west dominated by central four-storey tower with peaked roof and corner tourelles; I-plan, flared gables with stone coping at short legs; arched windows/entry, corbelled brick eaves; two storeys + attic (courtroom 2nd, glass-block windows); 1937 east addition doubling space in original design/materials; 1974 one/two-storey buff-brick south addition; 2000 40,000sqft east extension faithful to style (in footprint). NPS Section 7 + Photos (NW perspective, west elevation) viewed; county history for additions.

## Match decision

Chosen GERS `d4fe28bb-5aa6-4a36-8db0-df646df01e35` v2, score 115.0, dist 0.0 m,
area 2335.1 m², sources OpenStreetMap, Microsoft ML Buildings. Score 115 point-in + exact name, 2335.1m2 complex footprint, margin 115. Anchor vertex-mean; model sub-blocks placed on footprint xy extents (west historic x~-40, east extension to x~34, south block to y~-30).
Anchor = footprint ring vertex-mean (-93.29325016, 45.87728513), never the NRHP point
(-93.29350231099994, 45.877359908000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0.0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as documented; lettering not modelled.

West historic block + 4-storey tower/tourelles, east sympathetic wings, south blocky addition, arched openings, corbel band. Total = tower peak. Heights eave 9.2 m / total 18.0 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — nomination
text/photos (MN SHPO PDF for Coin School) were sufficient.

## Judge reviews

# Judge review — 77000748 Kanabec County Courthouse

Independent judge (separate from sculptor), stage-3 candidate render compared with nomination Section 7/photos in cache-mn8. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 2.0/2.0/1.5/3.0/2.0 = 2.10
Verdict: HELD
Largest discrepancy: Central four-storey west tower with peaked roof/tourelles is dwarfed at the end of blank slab wings, and the south addition is detached from the main block in render.
footprintProblem: wrong-shape

Evidence: 1894 Romanesque Revival buff brick/sandstone trim, west facade dominated by central four-storey tower with peaked roof and corner tourelles, I-plan flared gables, arched windows/entry, corbelled eaves, 1937 east and 1974 south additions, 2000 east extension in footprint; west/NW photos show tower as dominant element.
Massing/roof: historic block, east extension and south block are undifferentiated long slabs with shallow hip roofs; flared gables absent, tower height/peak does not dominate.
Openings/bays: arched windows coded but sparse/tiny on huge blank walls; west entry and courtroom glass-block rhythm not legible.
Features: tourelles, stone coping, corbel band and arched entry not identifiable at render scale.
Materials/colour: buff brick/dark roof/brown trim broadly right, but flat and untextured in render.
Footprint fit: GERS identity is certain (score 115, exact name, 2335.1 m2), but sub-block placement is wrong-shape: south block (y -29.8..-14.2) is separated from main blocks (y >=0), leaving a detached building.
Regression/detail check: window regularity is mechanical and too sparse for Romanesque bays; tower peak/tourelles are silhouette-critical and effectively missing, no signage issue. Fix tower dominance and connect/place south addition within footprint before detail.
leaveOffMap: south addition detached and tower not identifiable; publishing would misplace part of the complex.
