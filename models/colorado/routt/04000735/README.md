---
nrhp_ref: 1049053
name: Summit Creek Ranger Station
state: colorado
county: routt
city: Columbine
address: Cty Rd. 129
gers_id: 6aff1d1e-1f77-484f-92b7-2bf52390c260
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.97602575
lat: 40.879628275
eave_height_m: 3.0
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000735.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000735.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000735
sculpt: sculpt.py
anchor:
  lon: -106.97602575
  lat: 40.879628275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007033CB5477BE5AC0ED8387C49870444039ECBE6378BE5AC01779FE59987044403A909A1B78BE5AC03CCBE2B4967044402856574F77BE5AC00CA36A05977044408214861277BE5AC08A54BDA195704440825FD9BB75BE5AC08F11F52796704440A075E84F76BE5AC064E2FB8799704440E7ABE46377BE5AC06458C51B997044407033CB5477BE5AC0ED8387C498704440
  bbox:
  - -106.976098
  - 40.8795664
  - -106.9759359
  - 40.8796854
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000735 — Summit Creek Ranger Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 (main cabin east wall) viewed: one-story 5-room log cabin, original 1912 side-gabled 37.5x17.25ft N-S axis plus perpendicular west addition 18.25x16.5ft, stone/mortar foundation, saddle-notched logs, intersecting gables, metal roof, east front door; separate 1921 garage not modelled.

## Match decision

assumptive nearest: score30.6 dist9.4m, 107m2/11.8x11.3m cross-plan fits cabin+addition (~88m2); 32m2 candidate 29m away is garage-scale, rejected for main cabin. Flagged assumptive (<34).
Chosen GERS `6aff1d1e-1f77-484f-92b7-2bf52390c260` v1, score 30.6, dist 9.4 m,
area 107 m², margin 20.0, sources OpenStreetMap, Overture height None, name None, evidence ['dist 9.4m'].
Anchor = footprint ring vertex-mean (-106.97602575, 40.879628275), never the NRHP point [-106.97611904299998, 40.87952003600003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.8×11.3 m block (u at -75.4°, front +v), gable_u roof, 1 story.
2. Openings/features: 4 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.0 m / total 5.0 m — one-story log cabin photo proportion, steep gable.
Gaps/inference: cross-gable addition simplified to footprint rectangle; garage/outhouse not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 04000735 Summit Creek Ranger Station (routt County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/3/2.5/3.5/3.5 = 3.00
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: intersecting-gable log cabin (main + perpendicular west addition) simplified to single hip-like roof block; log coursing/saddle notches and east entry porch only token
footprintProblem: none — assumptive match, cross-plan area plausible
