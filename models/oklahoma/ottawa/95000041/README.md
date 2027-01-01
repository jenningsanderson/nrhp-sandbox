---
nrhp_ref: '95000041'
name: Miami Marathon Oil Company Service Station
state: oklahoma
county: ottawa
city: Miami
address: 331 S. Main St.
gers_id: c1152f3a-2668-409d-aa24-1cc1d817486e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; identity_held low margin; awaiting independent judge
lon: -94.877275
lat: 36.869725
eave_height_m: 4.4
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000041.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000041.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000041
sculpt: sculpt.py
anchor:
  lon: -94.877275
  lat: 36.869725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006f4b3f3c26b857c023597677536f4240642a583e26b857c089f60c3c526f42405fa16a4f24b857c023bbd232526f4240d6027b4c24b857c0056eddcd536f42401706764625b857c0ed2b0fd2536f4240e165e14625b857c0a6db6d72536f42406f4b3f3c26b857c023597677536f4240
  bbox:
  - -94.877334
  - 36.869696
  - -94.877216
  - 36.869746
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues; identity_held low margin; awaiting independent judge
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000041 — Miami Marathon Oil Company Service Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photo 1 viewed: 1929 Miami Marathon Oil station, one-story square white glazed-brick Neoclassical Revival miniature Greek temple, moderately pitched front-gable roof, full-height pedimented portico/porte-cochere service bay on two white classical concrete columns on square pedestals/raised pump base, white disk in pediment, crown molding/boxed eaves, recessed five-panel entry flanked 24-light steel casements, side elevations two 12-light casements each, rear three doors.

## Match decision

Chosen GERS `c1152f3a-2668-409d-aa24-1cc1d817486e` v1, score 26.0, dist 14.0 m,
area 50 m², sources OpenStreetMap, evidence ['dist 14.0m'].
ASSUMPTIVE identity_held: nearest footprint 14.0m score 26.0 area 50.3m2 10.5x5.4m square station; rejected 230.0m2 footprint 14.6m north as larger neighbour/complex. Margin 0.6 - size/form convergence, flagged. Anchor = footprint ring vertex-mean (-94.877275, 36.869725), never the NRHP point
(-94.87706351499997, 36.86977581200006).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-5.2,5.3]
   v[-3.2,2.2], u at -0.7°,
   eave 4.4 m / total 6.6 m; roof/form per evidence in sculpt.py.
2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2).
3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3);
   lettering not modelled. Palette wall [0.9, 0.88, 0.84, 1] roof [0.4, 0.38, 0.36, 1] accent [0.55, 0.54, 0.5, 1],
   texture brick.

Gaps/inference: identity_held low margin; awaiting independent judge. Unseen elevations follow documented rhythm.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: low margin") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 95000041 Miami Marathon Oil Company Service Station
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: low margin
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photo 1 viewed: 1929 Miami Marathon Oil station, one-story square white glazed-brick Neoclassical Revival miniature Greek temple, moderately pitched front-gable roof, full-height pedimented portico/porte-cochere service bay on two white classical concrete columns on square pedestals/raised pump base, white disk in pediment, crown molding/boxed eaves, recessed five-panel entry flanked 24-light steel caseme Model: 1. Massing: footprint-rooted rect u[-5.2,5.3] v[-3.2,2.2], u at -0.7°, eave 4.4 m / total 6.6 m; roof/form per evidence in sculpt.py. 2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2). 3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3); lettering not mo Match: score 26.0, dist 14.0 m, area 50 m², sources OpenStreetMap, evidence ['dist 14.0m']. ASSUMPTIVE identity_held: nearest footprint 14.0m score 26.0 area 50.3m2 10.5x5.4m square station; rejected 230.0m2 footprint 14.6m north as larger neighbour/complex. Margin 0.6 - size/form convergence, flagged. Anc Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (7 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: low margin
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
