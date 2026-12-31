---
nrhp_ref: '93000514'
name: Cima Park Fire Guard Station
state: arizona
county: cochise
city: Douglas
address: In Chiricahua Wilderness NE of Douglas, Coronado NF
gers_id: 45d787be-0e7d-4289-b6ac-c79a5681ed89
overture_version: 1
status: held
held_reason: 'identity_held: exact-name candidate 69.5m, NRHP point offset; complex,
  cabin only'
lon: -109.28323728
lat: 31.8618766
eave_height_m: 3.0
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000514.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000514.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000514
sculpt: sculpt.py
anchor:
  lon: -109.28323728
  lat: 31.8618766
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b469b63c20525bc0fe75b867a7dc3f406c58f89f21525bc01191f52fa4dc3f403dd7f7e120525bc019ea0b7ca0dc3f40ba884a7e1f525bc006cfceb3a3dc3f40b469b63c20525bc0fe75b867a7dc3f40
  bbox:
  - -109.2833023
  - 31.8618238
  - -109.2831722
  - 31.8619294
publishable: false
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: 'identity_held: exact-name candidate 69.5m, NRHP point offset; complex,
    cabin only'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000514 — Cima Park Fire Guard Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

c.1935 Cima Park cabin: 1-story rectangular horizontal corner-notched log, rubble stone foundation, open porch NE side, high gable roof (wood shingle orig., rolled asphalt), panelled door 6 panes top, 4/4 DH + 6-pane casement windows (Section 7 + photo). Complex of 4, modelled named cabin only.

## Match decision

Chosen GERS `45d787be-0e7d-4289-b6ac-c79a5681ed89` v1, score 25.0, dist 69.5 m,
area 73.3 m², sources OpenStreetMap, name Cima Park Fire Guard Station.
exact-name 'Cima Park Fire Guard Station' 73.3m2 at 69.5m (NRHP point offset in canyon); barn candidate rejected as secondary. Identity: identity_held: named but point offset; complex, cabin only.
Anchor = footprint ring vertex-mean (-109.28323728, 31.86187660), never the NRHP point
([-109.28253438399997, 31.861559518000035]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.7×7.6 m block on footprint axes
   (u at -145.9°, front at +v), roof form per evidence (gable_u).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.42, 0.3, 0.2, 1], roof [0.38, 0.34, 0.3, 1], accent [0.25, 0.22, 0.2, 1],
   texture log.

Heights eave 3.0 m / total 5.4 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 93000514 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 4/3.5/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: complex modelled as named cabin only; rubble-stone foundation and corner-notching are simplified
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Rectangular log cabin, high gable, open porch and panelled-door/small-window rhythm match Section 7 and photo. Exact-name footprint supports identity despite the offset NRHP point. Porch posts are generic columns rather than rustic posts.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Windows regular; roof/porch silhouette correct, no invented dormers or signage.
