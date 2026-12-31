---
nrhp_ref: '16000631'
name: Beaver Creek School
state: arizona
county: yavapai
city: Rimrock
address: 4810 E. Beaver Creek Rd.
gers_id: 70b2c9bd-d82e-4e71-871d-d8354df9a571
overture_version: 2
status: finished
held_reason: null
lon: -111.7653308
lat: 34.6564246
eave_height_m: 3.6
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000631.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000631.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000631
sculpt: sculpt.py
anchor:
  lon: -111.7653308
  lat: 34.6564246
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f1aceea2f9f05bc0c111eedf065441402cf015ddfaf05bc02547f075085441409ca223b9fcf05bc075385f9104544140625ffc7efbf05bc010035dfb02544140f1aceea2f9f05bc0c111eedf06544140
  bbox:
  - -111.765425
  - 34.656341
  - -111.7652366
  - 34.6565082
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000631 — Beaver Creek School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

1932 Rock Schoolhouse: one-story rectangular 54x24ft4in unquarried local limestone, medium-pitch front-gable composition-shingle roof, shingled wood gable siding, front/rear entrances centered on short walls, peeled-wood-pole front porch, stone chimney mass (non-functioning), wood hopper windows. Text+elevation figures read; Photos placeholder.

## Match decision

Chosen GERS `70b2c9bd-d82e-4e71-871d-d8354df9a571` v2, score 90.0, dist 0.0 m,
area 145.7 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Score 90 point-in-footprint 145.7m2 (54x24ft=120m2 plus porch); modelled on footprint axes.
Anchor = footprint ring vertex-mean (-111.76533080, 34.65642460), never the NRHP point [-111.76532099999997, 34.65642100000008].

## Model / stages / palette / heights

1. Massing: modelled 16.5×7.4 m block on footprint axes (u at 52°, front at +v, centre offset 0,0 m), roof form per evidence; cross-gables kept distinct where documented.
2. Openings/features: bay rhythm, doors/windows placed on the modelled walls (never the merged-footprint bbox), porches attached to and legible on the front wall where documented; no unevidenced chimneys/dormers.
3. Refinement: bands, porch columns/rails, chimneys/dormers/signage only as documented; lettering not modelled. Palette wall [0.7, 0.62, 0.5, 1], roof [0.4, 0.36, 0.32, 1], accent [0.22, 0.26, 0.24, 1], texture stone — from evidence, not generic tan.

Heights eave 3.6 m / total 5.9 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 16000631 (Yavapai, Arizona tranche az5-0, independent judge, not sculptor)

Scores: 4/3.5/3.5/4/4.5 = 3.90
Verdict: PASS
Largest discrepancy: peeled-pole front porch and centered short-wall entrances are on far end and weakly legible
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Rectangular limestone school, medium front-gable roof, stone chimney and regular hopper windows match text/elevations and 54x24ft dimensions; score-90 footprint. Shingled gable siding distinction is subtle.

Evidence: nomination text/photos in cache-az5-0 (placeholder/not-digitized cases noted above), README evidence/match, candidate.gltf render via pipeline/render_gltf_png.py. Renderer ignores wall texture (tan default), so materials judged from sculpt palette/texture type, not render wall colour; painter's-algorithm triangle artefacts not scored as geometry.

## Regression / detail check
Window/opening regularity, silhouette details (chimneys, dormers, signage, finials/statue-vs-spire) checked against nomination/photos above; no complexity-without-evidence regression credited. Fix round should address largest discrepancy first, then re-judge.
