---
nrhp_ref: '82003708'
name: McKinney, Collin, House
state: oklahoma
county: wagoner
city: Wagoner
address: 1106 7th St., SE
gers_id: 0d286a6a-cd81-4629-8c14-2712df571384
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: identity_held: rejected 43m2 nearest fragment
  (score36.2, too small for 45x55ft house); chose 264m2 candidate dist16.3m size convergence;
  awaiting independent judge'
lon: -95.36216
lat: 35.951484
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003708.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003708.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003708
sculpt: sculpt.py
anchor:
  lon: -95.36216
  lat: 35.951484
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ad1cb51d2ed757c0879c082ccaf941400c5300312ed757c00554933bc7f94140b4b4ae2c2cd757c02fa52e19c7f941400169ff032cd757c0af0f4647cdf9414012e225932ed757c0eaf9e472cdf9414065f789a82ed757c0ecd74235caf94140ad1cb51d2ed757c0879c082ccaf94140
  bbox:
  - -95.362223
  - 35.951389
  - -95.362061
  - 35.951582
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
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: identity_held: rejected 43m2 nearest
    fragment (score36.2, too small for 45x55ft house); chose 264m2 candidate dist16.3m
    size convergence; awaiting independent judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003708 — McKinney, Collin, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Territorial Homes text+photos: two-story rectangular clapboard 45x55ft hip roof sandstone foundation, front 5ft porch extends 25ft then down east side, flat porch roof rectangular sandstone coursed-rubble posts 2ft stone wall, front first floor two 1/1, second five 1/1, west/east multiple 1/1, one interior chimney, east enclosed porch. Photos viewed.

## Match decision

Chosen GERS `0d286a6a-cd81-4629-8c14-2712df571384` v4, score 23.7, dist 16.3 m,
area 264 m², sources Microsoft ML Buildings, evidence ['dist 16.3m'].
identity_held: rejected 43m2 nearest fragment (score36.2, too small for 45x55ft house); chose 264m2 candidate dist16.3m size convergence. Anchor = footprint ring vertex-mean (-95.362160, 35.951484), never the NRHP point
(-95.36240122899994, 35.951527371000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.7×16.8 m block at frame centre (1.15, 2.43), u at 0°,
   front N, roof hip, eave 6.4 m / total 8.6 m.
2. Openings: 4 front bays, 5 side bays, floors [0, 3.2], window (0.95, 1.8) m
   kind rect, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.92, 0.9, 0.84, 1] roof [0.25, 0.24, 0.23, 1] accent [0.58, 0.52, 0.44, 1],
   texture clapboard.

Gaps/inference: identity confidence medium; porch wrap simplified to front. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("identity/footprint held: 'identity_held: identity_held: rejected 43m2 nearest fragment (score36.2, too small for 45x55ft house); chose 264m2 candidate dist16.3m size convergence; a") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 82003708 McKinney, Collin, House
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: 'identity_held: identity_held: rejected 43m2 nearest fragment (score36.2, too small for 45x55ft house); chose 264m2 candidate dist16.3m size convergence; awaiting independent judge'
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Territorial Homes text+photos: two-story rectangular clapboard 45x55ft hip roof sandstone foundation, front 5ft porch extends 25ft then down east side, flat porch roof rectangular sandstone coursed-rubble posts 2ft stone wall, front first floor two 1/1, second five 1/1, west/east multiple 1/1, one interior chimney, east enclosed porch. Photos viewed. Model: 1. Massing: footprint-rooted 13.7×16.8 m block at frame centre (1.15, 2.43), u at 0°, front N, roof hip, eave 6.4 m / total 8.6 m. 2. Openings: 4 front bays, 5 side bays, floors [0, 3.2], window (0.95, 1.8) m kind rect, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in  Match: score 23.7, dist 16.3 m, area 264 m², sources Microsoft ML Buildings, evidence ['dist 16.3m']. identity_held: rejected 43m2 nearest fragment (score36.2, too small for 45x55ft house); chose 264m2 candidate dist16.3m size convergence. Anchor = footprint ring vertex-mean (-95.362160, 35.951484), never  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 win calls, 3 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/4/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: 'identity_held: identity_held: rejected 43m2 nearest fragment (score36.2, too small for 45x55ft house); chose 264m2 candidate dist16.3m size convergence; awaiting independent judge'
footprintProblem: too-small
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
