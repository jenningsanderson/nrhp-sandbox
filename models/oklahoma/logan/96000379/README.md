---
nrhp_ref: '96000379'
name: Debo, Angie, House
state: oklahoma
county: logan
city: Marshall
address: 200 Oklahoma Ave.
gers_id: 56ed6464-adec-4549-bfdd-62fa3831f450
overture_version: 4
status: finished
held_reason: null
lon: -97.623398
lat: 36.155134
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000379.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000379.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000379
sculpt: sculpt.py
anchor:
  lon: -97.623398
  lat: 36.155134
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007284b12ae76758c0bad4ad43da1342409d6bf35ae46758c0ae9cbd33da13424020eeea55e46758c02a28fb9ddc134240f506a925e76758c0a1a014addc1342407284b12ae76758c0bad4ad43da134240
  bbox:
  - -97.623484
  - 36.155096
  - -97.623311
  - 36.155172
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000379 — Debo, Angie, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text+photo: one-story weatherboard Bungalow/Craftsman, asphalt front-gable roof, east facade full-width integral porch three tapered wood columns on brick piers, offset glazed door, paired 3/1 windows, south five windows exposed rafter tails red brick ridge chimney, north seven windows central red brick eave-wall chimney, rear shed addition. Photo viewed.

## Match decision

Chosen GERS `56ed6464-adec-4549-bfdd-62fa3831f450` v4, score 35.8, dist 4.2 m,
area 126 m², sources Microsoft ML Buildings, evidence ['dist 4.2m'].
score 35.8 dist 4.2m; long 15.4x8.1m plan fits house+rear addition. Anchor = footprint ring vertex-mean (-97.623398, 36.155134), never the NRHP point
(-97.62342666599994, 36.15505933600008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.4×8.1 m block at frame centre (0.0, 0.0), u at -1°,
   front E, roof gable_u, eave 3.4 m / total 5.6 m.
2. Openings: 3 front bays, 5 side bays, floors [0], window (0.95, 1.6) m
   kind rect, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.92, 0.9, 0.84, 1] roof [0.25, 0.24, 0.23, 1] accent [0.55, 0.32, 0.26, 1],
   texture clapboard.

Gaps/inference: garage (second contributing building) not modelled. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front. Addresses judge's largest discrepancy ("garage (second contributing building) not modelled") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

## Judge reviews

# Judge — 96000379 Debo, Angie, House
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: garage (second contributing building) not modelled
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Text+photo: one-story weatherboard Bungalow/Craftsman, asphalt front-gable roof, east facade full-width integral porch three tapered wood columns on brick piers, offset glazed door, paired 3/1 windows, south five windows exposed rafter tails red brick ridge chimney, north seven windows central red brick eave-wall chimney, rear shed addition. Photo viewed. Model: 1. Massing: footprint-rooted 15.4×8.1 m block at frame centre (0.0, 0.0), u at -1°, front E, roof gable_u, eave 3.4 m / total 5.6 m. 2. Openings: 3 front bays, 5 side bays, floors [0], window (0.95, 1.6) m kind rect, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in scu Match: score 35.8, dist 4.2 m, area 126 m², sources Microsoft ML Buildings, evidence ['dist 4.2m']. score 35.8 dist 4.2m; long 15.4x8.1m plan fits house+rear addition. Anchor = footprint ring vertex-mean (-97.623398, 36.155134), never the NRHP point (-97.62342666599994, 36.15505933600008). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 3 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: garage (second contributing building) not modelled
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
