---
nrhp_ref: '84003143'
name: Methodist Church of Marshall
state: oklahoma
county: logan
city: Marshall
address: Off OK 74
gers_id: 10473c25-a825-4847-9fde-369cb195c0cd
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity_held: identity_held: assumptive cluster choice score
  23.2 dist 16.8m; 13.3x8.4m/111m2 nave-sized candidate chosen over 48m2 nearest fragment
  and northern house candidate; awaiting independent judge'
lon: -97.623387
lat: 36.154531
eave_height_m: 4.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003143.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003143.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003143
sculpt: sculpt.py
anchor:
  lon: -97.623387
  lat: 36.154531
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002c26db65e46758c05f43705cc613424014cd0358e46758c07bc674d7c8134240c5f8d5c1e66758c05275d9f9c8134240dd51adcfe66758c035f2d47ec61342402c26db65e46758c05f43705cc6134240
  bbox:
  - -97.623463
  - 36.154491
  - -97.623312
  - 36.154571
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
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality
    noted, iteration continues; identity_held: identity_held: assumptive cluster choice
    score 23.2 dist 16.8m; 13.3x8.4m/111m2 nave-sized candidate chosen over 48m2 nearest
    fragment and northern house candidate; awaiting independent judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003143 — Methodist Church of Marshall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text+photos: 1898 one-story rectangular gabled Carpenter Gothic clapboard church, west facade double-door entry in NW-corner bell tower, triangular-arched transom+hood mould, tent roof square base finial, two sash windows south of tower, Gothic arch windows simple tracery, rear hipped three-sided bay. Photos viewed.

## Match decision

Chosen GERS `10473c25-a825-4847-9fde-369cb195c0cd` v4, score 23.2, dist 16.8 m,
area 111 m², sources Microsoft ML Buildings, evidence ['dist 16.8m'].
identity_held: assumptive cluster choice score 23.2 dist 16.8m; 13.3x8.4m/111m2 nave-sized candidate chosen over 48m2 nearest fragment and northern house candidate. Anchor = footprint ring vertex-mean (-97.623387, 36.154531), never the NRHP point
(-97.62315590699995, 36.15465055000004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.3×8.4 m block at frame centre (-0.0, -0.0), u at -2°,
   front W, roof gable_u, eave 4.2 m / total 8.6 m.
2. Openings: 3 front bays, 3 side bays, floors [0], window (0.9, 2.0) m
   kind gothic, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.92, 0.9, 0.84, 1] roof [0.25, 0.24, 0.23, 1] accent [0.45, 0.46, 0.48, 1],
   texture clapboard.

Gaps/inference: identity confidence medium; Marshall house cluster ambiguity flagged. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

5. Judge fix (stage 5): documented arched openings aligned on the front face; tower/belfry arched opening and pyramidal cap centred on front; entry transom light and continuous sill band; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: 'identity_held: identity_held: assumptive cluster choice score 23.2 dist 16.8m; 13.3x8.4m/111m2 nave-sized candidate chosen over 48m2 nearest fragment and ") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003143 Methodist Church of Marshall
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3.5/3.5/2 = 2.90
Verdict: HELD
Largest discrepancy: identity/footprint held: 'identity_held: identity_held: assumptive cluster choice score 23.2 dist 16.8m; 13.3x8.4m/111m2 nave-sized candidate chosen over 48m2 nearest fragment and northern house candidate; awaiting independent judge'
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Text+photos: 1898 one-story rectangular gabled Carpenter Gothic clapboard church, west facade double-door entry in NW-corner bell tower, triangular-arched transom+hood mould, tent roof square base finial, two sash windows south of tower, Gothic arch windows simple tracery, rear hipped three-sided bay. Photos viewed. Model: 1. Massing: footprint-rooted 13.3×8.4 m block at frame centre (-0.0, -0.0), u at -2°, front W, roof gable_u, eave 4.2 m / total 8.6 m. 2. Openings: 3 front bays, 3 side bays, floors [0], window (0.9, 2.0) m kind gothic, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in  Match: score 23.2, dist 16.8 m, area 111 m², sources Microsoft ML Buildings, evidence ['dist 16.8m']. identity_held: assumptive cluster choice score 23.2 dist 16.8m; 13.3x8.4m/111m2 nave-sized candidate chosen over 48m2 nearest fragment and northern house candidate. Anchor = footprint ring vertex-mean (-97 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/4/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: 'identity_held: identity_held: assumptive cluster choice score 23.2 dist 16.8m; 13.3x8.4m/111m2 nave-sized candidate chosen over 48m2 nearest fragment and northern house candidate; awaiting independent judge'
footprintProblem: too-small
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds documented arched openings aligned on the front face; tower/belfry arched opening and pyramidal cap centred on front; entry transom light and continuous sill band; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
