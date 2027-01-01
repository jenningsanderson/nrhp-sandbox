---
nrhp_ref: 1835232
name: Commandant of Cadets Building, US Air Force Academy
state: colorado
county: arapahoe
city: Aurora
address: 1016 Boston St.
gers_id: b2f71d15-3926-42e4-8946-2439e79e1b63
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.87794245333333
lat: 39.72992630666667
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000340.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000340.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000340
sculpt: sculpt.py
anchor:
  lon: -104.87794245333333
  lat: 39.72992630666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000818B5FC232385AC082870E266ADD4340ED7200B331385AC05A283EE367DD434090AA81412D385AC0EC3191D26CDD4340E37D665A2C385AC03F726BD26DDD434007825BD22C385AC0FDF26ED16EDD43400D3F93582D385AC03E247CEF6FDD4340411E0B1B2F385AC0BC1D86FB6DDD4340ACFCD75E30385AC0CCC4BEAE70DD4340650E93BA2E385AC00DDC268172DD43404DF73AA92F385AC0F41D577E74DD4340E561A1D634385AC0C73BD1BF6EDD434068A219D533385AC08DCD339B6CDD4340E6B22CF331385AC07A4265B26EDD4340BDC0519731385AC003E4F0EE6DDD4340B1A206D330385AC052B5824B6CDD4340818B5FC232385AC082870E266ADD4340
  bbox:
  - -104.878225
  - 39.7297329
  - -104.8777071
  - 39.7301176
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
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

# 07000340 — Commandant of Cadets Building, US Air Force Academy

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: 1942 one-story frame H-plan, horizontal drop siding corner boards, gabled composition roof overhanging eaves, 8/8 double-hung sash, concrete block foundation, projecting gabled wings flanking center, multi-story stepped brick chimney center facade.

## Match decision

name-convergence assumptive: score30 dist24m name Commandant of Cadets, 717m2 H-plan; next candidate 9618m2 campus rejected. Flagged <34.
Chosen GERS `b2f71d15-3926-42e4-8946-2439e79e1b63` v1, score 29.8, dist 24.5 m,
area 717 m², margin 29.8, sources OpenStreetMap, USGS Lidar, Overture height 4.6, name 'Commandant of Cadets', evidence ['dist 24.5m', "name-sim 0.57 'Commandant of Cadets'"].
Anchor = footprint ring vertex-mean (-104.87794245333333, 39.72992630666667), never the NRHP point [-104.87850992899996, 39.72992263700007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.4×28.4 m block (u at 35.6°, front +v), gable_u roof, 1 story.
2. Openings/features: 6 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.4 m / total 5.6 m — Overture 4.6m between eave/ridge; form-based eave/total.
Gaps/inference: H-plan courtyards simplified to footprint rectangle; wings/chimney indicated. Mapillary not used.

## Judge reviews

# Independent judge — 07000340 Commandant of Cadets Building, US Air Force Academy (arapahoe County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/2.5/2.5/3.5/3.5 = 2.90
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: H-plan courtyards and projecting gabled wings lost in rectangle; stepped brick chimney present but 8/8 sash rhythm sparse/tiny
footprintProblem: none — assumptive name match
