---
nrhp_ref: 74000594
name: Hahns Peak Schoolhouse
state: colorado
county: routt
city: Hahns Peak
address: Main St.
gers_id: 1da9f011-32ba-440d-adc6-751f5604ef6f
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.94439445
lat: 40.8062639
eave_height_m: 3.4
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000594.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000594.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000594
sculpt: sculpt.py
anchor:
  lon: -106.94439445
  lat: 40.8062639
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004AE93EA56FBC5AC0C7BEBF9C3467444025ABC72272BC5AC0D352D4F434674440C6B9974572BC5AC03FB3DAB232674440EBF70EC86FBC5AC0341FC65A326744404AE93EA56FBC5AC0C7BEBF9C34674440
  bbox:
  - -106.9444746
  - 40.8062242
  - -106.9443143
  - 40.8063036
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000594 — Hahns Peak Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination text + Photo 1 viewed: Hahns Peak schoolhouse, lap siding originally green white trim (white for 25yrs at listing), gable metal roof, open belfry with bell at front ridge, tall stovepipe/chimney, small shed vestibule at front, cement foundation, side windows.

## Match decision

score33.7 dist6.3m margin0.9 over 54m2 candidate at 7.2m; chosen 99m2/12.9x7.6m fits schoolhouse+vestibule in photo, smaller candidate rejected as outbuilding-scale. Near-threshold, flagged.
Chosen GERS `1da9f011-32ba-440d-adc6-751f5604ef6f` v1, score 33.7, dist 6.3 m,
area 99 m², margin 0.9, sources OpenStreetMap, Overture height None, name None, evidence ['dist 6.3m'].
Anchor = footprint ring vertex-mean (-106.94439445, 40.8062639), never the NRHP point [-106.94436427299996, 40.80616986100006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.9×7.6 m block (u at -5.2°, front +v), gable_v roof, 1 story.
2. Openings/features: 2 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.4 m / total 6.0 m — one-story school + belfry/photo.
Gaps/inference: vestibule as front box; green original color used per text. Mapillary not used.

## Judge reviews

# Independent judge — 74000594 Hahns Peak Schoolhouse (routt County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3.5/3/2.5/3.5/3.5 = 3.20
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: open belfry with bell shrunk to small roof token and shed vestibule/stovepipe barely read; gable schoolhouse massing and side windows otherwise match photo
footprintProblem: none — near-threshold ambiguous match flagged
