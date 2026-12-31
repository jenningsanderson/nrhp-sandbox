---
nrhp_ref: '87000749'
name: Gung'l, John, House
state: arizona
county: cochise
city: Willcox
address: 210 S. El Paso Ave.
gers_id: 62dd7c48-b91d-41e9-87f0-422f5212ace7
overture_version: 1
status: finished
held_reason: null
lon: -109.83685652
lat: 32.25290645
eave_height_m: 3.7
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000749.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000749.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000749
sculpt: sculpt.py
anchor:
  lon: -109.83685652
  lat: 32.25290645
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e28d716a8c755bc0ffcd8b135f204040576d48ed8f755bc0a490bf0f622040405d13776190755bc02214008860204040759dfccc8f755bc0edd22b0a602040403394c95f90755bc0e8493e1b5e204040708ad8718d755bc00d88b59d5b204040e28d716a8c755bc0ffcd8b135f204040
  bbox:
  - -109.8369373
  - 32.2527959
  - -109.8366953
  - 32.2529926
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000749 — Gung'l, John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1920 Craftsman Bungalow, fired brick (El Paso), high gable roof, corbelled chimney, shed dormer two lights, exposed rafters, 9/1 DH brick surround plain lintel, central panel door 1 light, recessed veranda no rail on pedestals (inventory form + photo; Text not digitized).

## Match decision

Chosen GERS `62dd7c48-b91d-41e9-87f0-422f5212ace7` v1, score 39.5, dist 0.5 m,
area 267.8 m², sources OpenStreetMap, name None.
score 39.5, 267.8m2 at 0.5m; footprint larger than house (veranda/additions), modelled main block within it. Identity: identity confident; footprint oversize.
Anchor = footprint ring vertex-mean (-109.83685652, 32.25290645), never the NRHP point
([-109.83693019599997, 32.252893792000066]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18×12 m block on footprint axes
   (u at 153.5°, front at +v), roof form per evidence (gable_u).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.55, 0.32, 0.24, 1], roof [0.38, 0.34, 0.3, 1], accent [0.92, 0.9, 0.84, 1],
   texture brick.

Heights eave 3.7 m / total 6.8 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 87000749 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 3.5/3.5/4/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: footprint oversize for the house (veranda/additions); shed dormer is a crude box and exposed rafters are not legible
footprintProblem: too-big

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
High gable, recessed veranda on pedestals, corbelled chimney position and brick palette/texture capture the Craftsman bungalow. Modelled main block sits within the oversize footprint at the NRHP point. Dormer two-light detail and 9/1 sash pattern are simplified.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Openings regular; chimney/dormer silhouette present, no regression into irregular windows.
