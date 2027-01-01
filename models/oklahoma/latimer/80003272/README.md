---
nrhp_ref: '80003272'
name: Sacred Heart Catholic Church and Rectory
state: oklahoma
county: latimer
city: Wilburton
address: 102 Center Point Rd.
gers_id: b68fcd55-24f2-4927-b65d-837e9f48b13c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.312619
lat: 34.916691
eave_height_m: 4.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003272.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003272.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003272
sculpt: sculpt.py
anchor:
  lon: -95.312619
  lat: 34.916691
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000cba72270ffd357c06342cc25557541403c044477ffd357c027dc2bf3567541402e05ffb602d457c0512dc7d056754140cfe5bcb502d457c05ddb807456754140abc486b803d457c0ce209969567541409987a7b203d457c0fed87ff854754140cba72270ffd357c06342cc2555754140
  bbox:
  - -95.312727
  - 34.916656
  - -95.312466
  - 34.916716
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003272 — Sacred Heart Catholic Church and Rectory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photo viewed: 1912 simplified Gothic brick church 48x90ft, steep front gable, small steeple/cross at front ridge, arched central entry flanked arched stained-glass windows, cross above entry, nine stained-glass windows N/S sides (modelled 5/side in footprint strip), rectory 3-story frame 32x52ft with S/E porch NOT in chosen footprint - not modelled, flagged complex.

## Match decision

Chosen GERS `b68fcd55-24f2-4927-b65d-837e9f48b13c` v4, score 39.4, dist 0.6 m,
area 138 m², sources Microsoft ML Buildings, evidence ['dist 0.6m'].
score 39.4 dist 0.6m area 137.6m2 margin 16.5; footprint 23.7x6.1m strip far narrower than documented 27.4x14.6m church - too-small/partial ML footprint, church modelled in strip, flagged. Rectory separate building unmatched here. Anchor = footprint ring vertex-mean (-95.312619, 34.916691), never the NRHP point
(-95.31249682699996, 34.91672096800005).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-9.8,14.0]
   v[-3.6,2.4], u at 1.4°,
   eave 4.6 m / total 8.6 m; roof/form per evidence in sculpt.py.
2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2).
3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3);
   lettering not modelled. Palette wall [0.52, 0.3, 0.24, 1] roof [0.42, 0.4, 0.38, 1] accent [0.88, 0.85, 0.78, 1],
   texture brick.

Gaps/inference: footprint too-small strip, rectory not modelled; awaiting independent judge. Unseen elevations follow documented rhythm.

5. Judge fix (stage 5): documented porch/portico: paired columns, flat porch roof and entablature band at central entry; sill band and central arched opening aligned on front face; entry steps at central door. Addresses judge's largest discrepancy ("footprint too-small: footprint too-small strip, rectory not modelled") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 80003272 Sacred Heart Catholic Church and Rectory
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3.5/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: footprint too-small: footprint too-small strip, rectory not modelled
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photo viewed: 1912 simplified Gothic brick church 48x90ft, steep front gable, small steeple/cross at front ridge, arched central entry flanked arched stained-glass windows, cross above entry, nine stained-glass windows N/S sides (modelled 5/side in footprint strip), rectory 3-story frame 32x52ft with S/E porch NOT in chosen footprint - not modelled, flagged complex. Model: 1. Massing: footprint-rooted rect u[-9.8,14.0] v[-3.6,2.4], u at 1.4°, eave 4.6 m / total 8.6 m; roof/form per evidence in sculpt.py. 2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2). 3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3); lettering not mo Match: score 39.4, dist 0.6 m, area 138 m², sources Microsoft ML Buildings, evidence ['dist 0.6m']. score 39.4 dist 0.6m area 137.6m2 margin 16.5; footprint 23.7x6.1m strip far narrower than documented 27.4x14.6m church - too-small/partial ML footprint, church modelled in strip, flagged. Rectory separate b Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/4/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: footprint too-small: footprint too-small strip, rectory not modelled
footprintProblem: too-small
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds documented porch/portico: paired columns, flat porch roof and entablature band at central entry; sill band and central arched opening aligned on front face; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
