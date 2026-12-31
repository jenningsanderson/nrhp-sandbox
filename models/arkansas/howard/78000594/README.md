---
nrhp_ref: '78000594'
name: Womack-Parker House
state: arkansas
county: howard
city: Nashville
address: Off AR 4
gers_id: b418f145-0af9-496e-bdec-064c773c0976
overture_version: 4
status: finished
held_reason: null
lon: -93.84666913
lat: 33.95396197
eave_height_m: 3.8
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000594.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000594.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000594
sculpt: sculpt.py
anchor:
  lon: -93.84666913
  lat: 33.95396197
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009b3bfa5f2e7657c02d6409c61cfa404034af343a317657c0c251f2ea1cfa404082a8a047317657c0b17ca7131afa40401ed5fa6c2e7657c0b14e95ef19fa40409b3bfa5f2e7657c02d6409c61cfa4040
  bbox:
  - -93.8467578
  - 33.9539165
  - -93.8465805
  - 33.9540075
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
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

# 78000594 — Womack-Parker House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Womack-Parker House (1878 Victorianized): three-bay single-pile central-hall house facing south, gable centered in south facade, rectangular plan with rear (north) additions, five-bay Eastlake front entry porch (walnut jigsaw work), screened east porch with well bay, double glass-panel entry + 3-light transom, Greek Revival antae/ogee cornice, flush boards in porch, weatherboard elsewhere, 4/4 windows, gable returns, frieze/ogee cornice, end pilasters, four corbelled chimneys (3 original). Log structures/smokehouse/cellar on property not modelled. Section 7 read; B&W photos viewed.

## Match decision

Chosen GERS `b418f145-0af9-496e-bdec-064c773c0976` v4, score 37.4, dist 2.6 m,
area 154.2 m², sources Microsoft ML Buildings.
score 37.4, dist 2.6 m, area 154.2 m2, margin 8.3; 16.1x9.6 m rectangle fits house+porches; smaller neighbours are outbuildings/log structures. Identity confident for main house.
Anchor = footprint ring vertex-mean (-93.84666913, 33.95396197), never the NRHP point
(-93.84671063699994, 33.953896463000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.1×9.6 m frame (u at -1.7°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: porch/chimney/bands/signage/identity features as documented.

Heights eave 3.8 m / total 6.2 m from nomination form and photo
proportion. Palette wall [0.92, 0.9, 0.84, 1], roof [0.5, 0.48, 0.45, 1], accent [0.35, 0.3, 0.25, 1], texture clapboard.
Gaps/inference: Rear additions/log buildings excluded; porch jigsaw detail simplified; colour inferred white from B&W photos. Mapillary not used — NPS text/photo pages sufficient.

## Judge reviews

# Judge — 78000594 Womack-Parker House

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 + embedded/B&W photo pages from sculptor cache (Photos PDF placeholder where noted in README); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with sculpt.py/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: south windows float on the porch-front plane ahead of the facade; Eastlake jigsaw porch work and screened east porch/well bay are absent
footprintProblem: none

Identity: confident: score 37.4 dist 2.6 m, b418f145-0af9-496e-bdec-064c773c0976.

Critique: Three-bay central-hall massing with centred south cross gable, five-bay front porch with columns/rail, central double door, cornice band and four corbelled chimneys read well against Section 7/photos. Rear additions/log outbuildings excluded as documented. Regression/detail: 4/4 window rhythm regular, chimney count correct, no spurious dormers/signage.
