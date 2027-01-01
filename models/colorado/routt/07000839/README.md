---
nrhp_ref: 07000839
name: Christian Science Society Building
state: colorado
county: routt
city: Steamboat Springs
address: 641 Oak St.
gers_id: b93eaa92-4f59-4b1c-88d7-bfa58ec42ce1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.832657775
lat: 40.486109925
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000839.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000839.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000839
sculpt: sculpt.py
anchor:
  lon: -106.832657775
  lat: 40.486109925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000105201414AB55AC089A8D3CB393E4440F882609F4AB55AC04D767D303A3E44402CD8A1F54BB55AC0DE6AE745373E4440C8FEC3A74AB55AC0859BE7E3353E44405D09EE5149B55AC0F5A67DCE383E4440515B34AE49B55AC0FB35A330393E4440C98E328749B55AC0488B3386393E4440BC2594194AB55AC0D6FD63213A3E4440105201414AB55AC089A8D3CB393E4440
  bbox:
  - -106.8327612
  - 40.4860196
  - -106.8326001
  - 40.4861508
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000839 — Christian Science Society Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: 1934 one-story 24x35.5ft front-gable log church, rubble/river-rock foundation ~2.5-3ft, entry vestibule with arched battened door, diagonal logs in gables, saw-toothed log bargeboard, metal panel roof, triple multi-light windows each side + smaller front window.

## Match decision

score35.8 dist4.2m margin31.4; 104m2/13.4x8.2m vs documented 79m2 incl vestibule — plausible, slight oversize.
Chosen GERS `b93eaa92-4f59-4b1c-88d7-bfa58ec42ce1` v2, score 35.8, dist 4.2 m,
area 104 m², margin 31.4, sources OpenStreetMap, Microsoft ML Buildings, Overture height 4.786469459533691, name None, evidence ['dist 4.2m'].
Anchor = footprint ring vertex-mean (-106.832657775, 40.486109925), never the NRHP point [-106.83261754399996, 40.48602369100007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.4×8.2 m block (u at 54.9°, front +v), gable_v roof, 1 story.
2. Openings/features: 1 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.4 m / total 6.2 m — Overture height 4.79m is below gable peak in photo; eave 3.4 total 6.2 from form.
Gaps/inference: vestibule/diagonal gable logs simplified; front window omitted for door bay. Mapillary not used.

## Judge reviews

# Independent judge — 07000839 Christian Science Society Building (routt County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/2.5/2/3.5/3.5 = 2.90
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: front-gable log church with entry vestibule, arched battened door, diagonal gable logs and saw-tooth bargeboard reads as plain gable block; triple multi-light side windows sparse/hidden
footprintProblem: none
