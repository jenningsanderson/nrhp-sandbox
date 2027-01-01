---
nrhp_ref: 77000382
name: South Park Community Church
state: colorado
county: park
city: Fairplay
address: 6th and Hathaway Sts.
gers_id: e83f0f5c-698d-41f6-9e2a-62e48db54665
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.99966325
lat: 39.22467775
eave_height_m: 4.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000382.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000382.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000382
sculpt: sculpt.py
anchor:
  lon: -105.99966325
  lat: 39.22467775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004A4B40A7FB7F5AC085A1C49DC19C434009EC2065FA7F5AC009861854C09C43406396E24FF97F5AC007C25FDDC29C4340A4F50192FA7F5AC084DD0B27C49C43404A4B40A7FB7F5AC085A1C49DC19C4340
  bbox:
  - -105.9997347
  - 39.2246194
  - -105.9995918
  - 39.2247361
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000382 — South Park Community Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Photos PDF viewed; Text PDF not digitized (photo-only))

Photos PDF viewed, Text PDF not digitized (photo-only): white board-and-batten Gothic church steep front gable, open belfry spire bell, lancet windows, small entry porch gable double doors, rose/round window gable.

## Match decision

score90 point-in margin46; 82m2, huge school footprint rejected.
Chosen GERS `e83f0f5c-698d-41f6-9e2a-62e48db54665` v2, score 90.0, dist 0.0 m,
area 82 m², margin 45.9, sources OpenStreetMap, Microsoft ML Buildings, Overture height 3.370122194290161, name None, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-105.99966325, 39.22467775), never the NRHP point [-105.99964244899996, 39.224696583000025].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.3×7.9 m block (u at 56.3°, front +v), gable_v roof, 1 story.
2. Openings/features: 3 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 4.4 m / total 8.2 m — Overture 3.37m below eave; spire form/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 77000382 South Park Community Church (park County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (photo-only — Text PDF not digitized); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/2.5/2.5/3.5/4 = 3.10
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: open belfry spire solid token, entry porch and rose window absent; lancet windows sparse vs photo
footprintProblem: none
