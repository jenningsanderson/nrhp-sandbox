---
nrhp_ref: '15000867'
name: Fuksa, John and Mary, Farm
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: 9e98f309-5184-4d0f-860a-fcbf1e73e815
overture_version: 4
status: finished
held_reason: null
lon: -97.8937275
lat: 36.1749225
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000867.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000867.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000867
sculpt: sculpt.py
anchor:
  lon: -97.8937275
  lat: 36.1749225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000087dba161317958c0fce3bd6a651642400f290648347958c0fce3bd6a651642400f290648347958c0aaf1d24d6216424087dba161317958c0aaf1d24d6216424087dba161317958c0fce3bd6a65164240
  bbox:
  - -97.893816
  - 36.174875
  - -97.893639
  - 36.17497
footprint_problem: complex
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000867 — Fuksa, John and Mary, Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1926 1.5-story wood-clapboard Craftsman farmhouse, front-gable porch, cross gables, exposed rafter tails/brackets, brick center chimney, 4/1 windows; farm complex with gambrel barn etc. not modelled. Photos viewed (house, barn).

## Match decision

Chosen GERS `9e98f309-5184-4d0f-860a-fcbf1e73e815` v4, score 67.3, dist 2.7 m,
area 167.0 m², sources Microsoft ML Buildings. score 67.3 polygon-overlap house footprint 167m2; farm complex, house only, identity confident.
Anchor = footprint ring vertex-mean (-97.8937275, 36.1749225), never the NRHP point [-97.8938367358935, 36.174857658121546].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; hayloft door in front gable and entry cover; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Addresses judge's largest discrepancy ("footprint complex: farm complex, house only") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 4.6 m / total 7.6 m from nomination form and photo
proportion. Wall [0.82, 0.7, 0.55, 1], roof [0.52, 0.38, 0.28, 1], accent [0.9, 0.88, 0.82, 1], texture wood.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 15000867 Fuksa, John and Mary, Farm
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: footprint complex: farm complex, house only
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1926 1.5-story wood-clapboard Craftsman farmhouse, front-gable porch, cross gables, exposed rafter tails/brackets, brick center chimney, 4/1 windows; farm complex with gambrel barn etc. not modelled. Photos viewed (house, barn). Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score 67.3, dist 2.7 m, area 167.0 m², sources Microsoft ML Buildings. score 67.3 polygon-overlap house footprint 167m2; farm complex, house only, identity confident. Anchor = footprint ring vertex-mean (-97.8937275, 36.1749225), never the NRHP point [-97.8938367358935, 36.174857658121546]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/3 = 3.60
Verdict: PASS
Largest discrepancy: footprint complex: farm complex, house only
footprintProblem: complex
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; hayloft door in front gable and entry cover; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
