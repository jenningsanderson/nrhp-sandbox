---
nrhp_ref: '16000087'
name: Excelsior Library
state: oklahoma
county: logan
city: Guthrie
address: 323 S. 2nd St.
gers_id: 28a00ece-1b79-4d60-869b-35f418feff22
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.427919
lat: 35.875143
eave_height_m: 4.6
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000087
sculpt: sculpt.py
anchor:
  lon: -97.427919
  lat: 35.875143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ead4f088655b58c03bb6549401f04140ecb886be605b58c0cfa33db901f041406f5287cb605b58c0e52f88a306f04140fd906dcf625b58c01ab9139106f04140fd906dcf625b58c027dd96c805f0414091ba9d7d655b58c027dd96c805f04140ead4f088655b58c03bb6549401f04140
  bbox:
  - -97.428072
  - 35.875048
  - -97.42778
  - 35.875203
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000087 — Excelsior Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text-only (Photos not digitized): one-story Modern brick flat-roof library, west section 46x50ft slightly taller, east 50x33ft, running bond, south facade entry in east wing double glass doors+transom under angled roof on engaged columns, stone knee wall, west wing six metal-frame windows stone sills engaged brick columns between, east elevation five 5-pane windows, decorative roof-edge trim/guttering.

## Match decision

Chosen GERS `28a00ece-1b79-4d60-869b-35f418feff22` v2, score 39.5, dist 0.5 m,
area 395 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 0.5m'].
score 39.5 dist 0.5m area 395m2 fits 46x50+50x33ft sections. Anchor = footprint ring vertex-mean (-97.427919, 35.875143), never the NRHP point
(-97.42792999999995, 35.875046000000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15×15 m block at frame centre (-7, -2), u at 9°,
   front S, roof flat, eave 4.6 m / total 4.9 m.
2. Openings: 6 front bays, 5 side bays, floors [0], window (1.6, 1.8) m
   kind rect, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.55, 0.32, 0.26, 1] roof [0.45, 0.46, 0.48, 1] accent [0.82, 0.78, 0.68, 1],
   texture brick.

Gaps/inference: no photos; canopy simplified; heights inferred one-story. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

5. Judge fix (stage 5): entry transom light and continuous sill band; entry steps at central door. Addresses judge's largest discrepancy ("no photos") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

## Judge reviews

# Judge — 16000087 Excelsior Library
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination text/photo-only evidence as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3.5/3/4 = 3.30
Verdict: HELD
Largest discrepancy: no photos
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Text-only (Photos not digitized): one-story Modern brick flat-roof library, west section 46x50ft slightly taller, east 50x33ft, running bond, south facade entry in east wing double glass doors+transom under angled roof on engaged columns, stone knee wall, west wing six metal-frame windows stone sills engaged brick columns between, east elevation five 5-pane windows, decorative roof-edge trim/guttering. Model: 1. Massing: footprint-rooted 15×15 m block at frame centre (-7, -2), u at 9°, front S, roof flat, eave 4.6 m / total 4.9 m. 2. Openings: 6 front bays, 5 side bays, floors [0], window (1.6, 1.8) m kind rect, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py; le Match: score 39.5, dist 0.5 m, area 395 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 0.5m']. score 39.5 dist 0.5m area 395m2 fits 46x50+50x33ft sections. Anchor = footprint ring vertex-mean (-97.427919, 35.875143), never the NRHP point (-97.42792999999995, 35.875046000000054). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 4 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/3.5/3/4 = 3.30
Verdict: HELD
Largest discrepancy: no photos
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds entry transom light and continuous sill band; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
