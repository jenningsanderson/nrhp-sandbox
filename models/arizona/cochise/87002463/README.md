---
nrhp_ref: '87002463'
name: Barfoot Lookout Complex
state: arizona
county: cochise
city: Portal
address: Buena Vista Peak
gers_id: 50005b9f-06ac-4327-873f-d1ade42029e2
overture_version: 1
status: finished
held_reason: null
lon: -109.27374586
lat: 31.91650772
eave_height_m: 3.0
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002463.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002463.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002463
sculpt: sculpt.py
anchor:
  lon: -109.27374586
  lat: 31.91650772
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000006917789384515bc0771a1f1ca2ea3f40d99e0f8585515bc072153026a2ea3f40623dff8785515bc0a3a53c049fea3f4021db430c85515bc0262834ff9eea3f402756fc9584515bc0a9aa2bfa9eea3f406917789384515bc0771a1f1ca2ea3f40
  bbox:
  - -109.2737751
  - 31.9164883
  - -109.2737168
  - 31.9165367
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002463 — Barfoot Lookout Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Barfoot Lookout cab (Photos PDF viewed; Text not digitized): square lookout cab, continuous window band all sides with mullions, low hip roof wide eaves, panelled lower walls, on rocky peak; complex of 3, modelled matched cab only.

## Match decision

Chosen GERS `50005b9f-06ac-4327-873f-d1ade42029e2` v1, score 57.0, dist 2.8 m,
area 28.8 m², sources OpenStreetMap, name Barfoot Lookout.
score 57.0, named 'Barfoot Lookout', 28.8m2 at 2.8m. Identity: identity confident; complex, cab only.
Anchor = footprint ring vertex-mean (-109.27374586, 31.91650772), never the NRHP point
([-109.27374151599997, 31.916463444000044]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 5.5×5.3 m block on footprint axes
   (u at 179.3°, front at +v), roof form per evidence (hip).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.75, 0.72, 0.66, 1], roof [0.38, 0.34, 0.3, 1], accent [0.25, 0.22, 0.2, 1],
   texture wood.

Heights eave 3.0 m / total 4.6 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 87002463 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 4/4/3.5/3.5/4 = 3.80
Verdict: PASS
Largest discrepancy: complex modelled as cab only; panelled lower walls and continuous mullioned window band are simplified
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Square cab, low hip roof with wide eaves and large window band on the visible sides match the lookout photo well; named footprint at 2.8 m is convincing. Lower-wall panelling and door detail are plain. Other complex buildings are correctly not invented.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Window band regular; antenna/chimney-like silhouette is minor, no statue/spire confusion.
