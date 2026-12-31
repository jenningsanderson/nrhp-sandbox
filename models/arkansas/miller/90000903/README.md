---
nrhp_ref: '90000903'
name: Canaan Baptist Church
state: arkansas
county: miller
city: Texarkana
address: Jct. of Laurel and 10th Sts.
gers_id: 48219aa5-3a96-485b-ad65-577f0f96273c
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.04174713
lat: 33.43306218
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000903.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000903.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000903
sculpt: sculpt.py
anchor:
  lon: -94.04174713
  lat: 33.43306218
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000009bf97a63ad8257c07b061e296cb74040d1990f63ad8257c05e0718a76bb7404091402894aa8257c0e1890fa26bb74040c6e0bc93aa8257c004bc163e6cb740400344c18ca98257c0da3c693c6cb74040af456689a98257c0315c1d0071b74040320add80aa8257c0855a780371b74040fc694881aa8257c0d2dd1a7d71b740404e171868ad8257c079dad08371b7404018778368ad8257c067e5a8ed70b74040caeda87bae8257c025242df070b740401eec037fae8257c03a45a22b6cb740409bf97a63ad8257c07b061e296cb74040
  bbox:
  - -94.0419004
  - 33.4329722
  - -94.0415977
  - 33.4331517
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000903 — Canaan Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photo sheets in Text PDF viewed; Photos PDF placeholder)

1929 single-story brick Colonial/Gothic Revival church, rectangular plan, hipped asphalt roof with intersecting wall gables, west front symmetrical with lower gable porch on square brick columns, arched opening, double doors with Gothic arched transom, arched louvered vent in gable, four upper + two lower 1/1 windows around porch, north/south central projecting gabled bays with three arched openings, rear shed behind parapet with six windows, concrete stair. Section 7 read; photo viewed.

## Match decision

Chosen GERS `48219aa5-3a96-485b-ad65-577f0f96273c` v5, score 90.0, dist 0.0 m,
area 510.6 m², sources Esri Community Maps, Microsoft ML Buildings.
score 90.0 point-in-footprint dist 0.0m area 510.6m2, margin 58.0; identity high.
Anchor = footprint ring vertex-mean (-94.04174713, 33.43306218), never the NRHP point
(-94.04170024399997, 33.43309507400005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.9×28.2 m extents on footprint axes
   (u at 90°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 6.6 m / total 9.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary checked where identity was ambiguous (no panoramas within
150 m) or not needed where NPS text/photos were sufficient.

## Judge reviews

# Judge — 90000903 (Miller County, Arkansas)

Independent judge (not sculptor). Evidence: nomination Section 7 in cache-miller-a/b (Photos PDF is placeholder PNG; photo sheets in Text PDF where digitized; 100009342/100011830 nomination not digitized), README match/evidence, render of candidate.gltf via pipeline/render_gltf_png.py. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: west gable porch on brick columns, Gothic transom and projecting gabled side bays do not read clearly
footprintProblem: none

Identity: high: point-in score 90 margin 58.
Critique: Hip roof with intersecting gables, brick-tan walls and arched openings present; louvered vent, rear shed/parapet and stair weak.
Regression/detail check: window regularity and silhouette checked against Section 7 (dormers, chimneys, turret/spire vs finial, signage/inscription, porch columns); defects above are placement/legibility, not added complexity. No sculpt.py edited.
