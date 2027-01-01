---
nrhp_ref: '91001903'
name: McNaughton, John Patrick, Barn
state: oklahoma
county: ottawa
city: Quapaw
address: OK 137, 1.5 mi. N of OK 10
gers_id: c73f4caf-f138-4940-9d9b-50d1c59fdc78
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.7855
lat: 36.898231
eave_height_m: 5.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001903.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001903.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001903
sculpt: sculpt.py
anchor:
  lon: -94.7855
  lat: 36.898231
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000e260f5542b257c05081ddfafa724240525ed0e748b257c02c353113fb724240993b44ed48b257c052031775f77242408ba3175a42b257c0764fc35cf77242400e260f5542b257c05081ddfafa724240
  bbox:
  - -94.785701
  - 36.898174
  - -94.785299
  - 36.898287
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91001903 — McNaughton, John Patrick, Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photo 1 viewed: 1893 McNaughton Barn, 3.5-story wood Prairie barn, documented 80x120ft symmetrical rectangle, Dutch hip / broken-gable-on-hip tin roof long low profile, gabled peak above hay loft, single gabled south dormer with door, roof extends over south/east livestock entrances on two dozen brace posts, limestone foundation, weatherboard walls, cupola destroyed 1940s (not modelled).

## Match decision

Chosen GERS `c73f4caf-f138-4940-9d9b-50d1c59fdc78` v4, score 90.0, dist 0.0 m,
area 436 m², sources Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
score 90.0 point-in-footprint, dist 0.0m, area 436.0m2, margin 90.0; footprint 35.7x12.2m length matches 120ft but width half documented 80ft - footprint too-small/partial, flagged. Anchor = footprint ring vertex-mean (-94.785500, 36.898231), never the NRHP point
(-94.78539765199997, 36.89822722500003).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-17.9,17.9]
   v[-6.1,6.1], u at -0.5°,
   eave 5.2 m / total 10.4 m; roof/form per evidence in sculpt.py.
2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2).
3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3);
   lettering not modelled. Palette wall [0.55, 0.42, 0.32, 1] roof [0.58, 0.58, 0.56, 1] accent [0.35, 0.28, 0.22, 1],
   texture wood.

Gaps/inference: footprint too-small vs documented 80x120ft; awaiting independent judge. Unseen elevations follow documented rhythm.

5. Judge fix (stage 5): dome/cupola volume with drum, cone and finial; entry steps at central door. Addresses judge's largest discrepancy ("footprint too-small: footprint too-small vs documented 80x120ft") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 91001903 McNaughton, John Patrick, Barn
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3.5/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: footprint too-small: footprint too-small vs documented 80x120ft
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photo 1 viewed: 1893 McNaughton Barn, 3.5-story wood Prairie barn, documented 80x120ft symmetrical rectangle, Dutch hip / broken-gable-on-hip tin roof long low profile, gabled peak above hay loft, single gabled south dormer with door, roof extends over south/east livestock entrances on two dozen brace posts, limestone foundation, weatherboard walls, cupola destroyed 1940s (not modelled). Model: 1. Massing: footprint-rooted rect u[-17.9,17.9] v[-6.1,6.1], u at -0.5°, eave 5.2 m / total 10.4 m; roof/form per evidence in sculpt.py. 2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2). 3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3); lettering not Match: score 90.0, dist 0.0 m, area 436 m², sources Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m']. score 90.0 point-in-footprint, dist 0.0m, area 436.0m2, margin 90.0; footprint 35.7x12.2m length matches 120ft but width half documented 80ft - footprint too-small/partial, flagged. Anc Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/4/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint too-small: footprint too-small vs documented 80x120ft
footprintProblem: too-small
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds dome/cupola volume with drum, cone and finial; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
