---
nrhp_ref: '82003714'
name: St James Episcopal Church
state: oklahoma
county: wagoner
city: Wagoner
address: 303 S. Church St.
gers_id: 35d2c469-dbd8-4181-858f-5a9ef3fcd0c5
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: identity_held assumptive nearest 6.9m score33.1;
  named Saint James candidate 36m west is later/larger church, rejected; awaiting
  independent judge'
lon: -95.373195
lat: 35.958417
eave_height_m: 4.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003714.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003714.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003714
sculpt: sculpt.py
anchor:
  lon: -95.373195
  lat: 35.958417
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009d578682e3d757c0359e639baffa41407a7e07f5e3d757c049edeafaaafa4140da61026de1d757c0eafe5657aafa4140046e8214e1d757c0f4b40dedadfa4140da8c7857e2d757c0594c6c3eaefa41409eb9e23de2d757c03b472e49affa41409d578682e3d757c0359e639baffa4140
  bbox:
  - -95.373288
  - 35.958323
  - -95.373113
  - 35.958484
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: identity_held assumptive nearest 6.9m
    score33.1; named Saint James candidate 36m west is later/larger church, rejected;
    awaiting independent judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003714 — St James Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text+photos: 1894 one-story clapboard church 35x45ft coursed ashlar sandstone foundation, front gable main body, rear three-sided hip nave, SE vestibule bell tower pyramidal roof louvered bell chamber diagonal entry door pointed-arch panels, south Gothic tracery window, simple cross gable point, asbestos shingles over clapboard. Photos viewed.

## Match decision

Chosen GERS `35d2c469-dbd8-4181-858f-5a9ef3fcd0c5` v4, score 33.1, dist 6.9 m,
area 198 m², sources Microsoft ML Buildings, evidence ['dist 6.9m'].
identity_held assumptive nearest 6.9m score33.1; named Saint James candidate 36m west is later/larger church, rejected. Anchor = footprint ring vertex-mean (-95.373195, 35.958417), never the NRHP point
(-95.37314229599997, 35.958526498000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.7×13.7 m block at frame centre (-0.51, -1.43), u at 0°,
   front S, roof gable_v, eave 4.4 m / total 8.8 m.
2. Openings: 2 front bays, 3 side bays, floors [0], window (1.2, 2.4) m
   kind gothic, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.92, 0.9, 0.84, 1] roof [0.25, 0.24, 0.23, 1] accent [0.45, 0.46, 0.48, 1],
   texture clapboard.

Gaps/inference: parish addition west approximated as wing; footprint includes addition. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front. Addresses judge's largest discrepancy ("identity/footprint held: 'identity_held: identity_held assumptive nearest 6.9m score33.1; named Saint James candidate 36m west is later/larger church, rejected; awaiting independen") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 82003714 St James Episcopal Church
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: 'identity_held: identity_held assumptive nearest 6.9m score33.1; named Saint James candidate 36m west is later/larger church, rejected; awaiting independent judge'
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Text+photos: 1894 one-story clapboard church 35x45ft coursed ashlar sandstone foundation, front gable main body, rear three-sided hip nave, SE vestibule bell tower pyramidal roof louvered bell chamber diagonal entry door pointed-arch panels, south Gothic tracery window, simple cross gable point, asbestos shingles over clapboard. Photos viewed. Model: 1. Massing: footprint-rooted 10.7×13.7 m block at frame centre (-0.51, -1.43), u at 0°, front S, roof gable_v, eave 4.4 m / total 8.8 m. 2. Openings: 2 front bays, 3 side bays, floors [0], window (1.2, 2.4) m kind gothic, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as i Match: score 33.1, dist 6.9 m, area 198 m², sources Microsoft ML Buildings, evidence ['dist 6.9m']. identity_held assumptive nearest 6.9m score33.1; named Saint James candidate 36m west is later/larger church, rejected. Anchor = footprint ring vertex-mean (-95.373195, 35.958417), never the NRHP point (-95. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: 'identity_held: identity_held assumptive nearest 6.9m score33.1; named Saint James candidate 36m west is later/larger church, rejected; awaiting independent judge'
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds tower/belfry arched opening and pyramidal cap centred on front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
