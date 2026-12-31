---
nrhp_ref: '93000518'
name: Rustler Park Fire Guard Station
state: arizona
county: cochise
city: Douglas
address: SE of Chiricahua NM, Coronado NF
gers_id: 1d12843d-be5e-42cd-a00e-84c14a1eb4a0
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.27848703
lat: 31.90261004
eave_height_m: 3.1
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000518.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000518.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000518
sculpt: sculpt.py
anchor:
  lon: -109.27848703
  lat: 31.90261004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000f4f11a05d2515bc0ddb1d82615e73f40c3503d88d3515bc03759fed714e73f406a36ea7cd3515bc008991a5712e73f40111c9771d3515bc0b05989d40fe73f40f464485fd2515bc0393d940d10e73f4077e73f5ad2515bc03acd02ed0ee73f40c43f6ce9d1515bc081c17f040fe73f40f4f11a05d2515bc0ddb1d82615e73f40
  bbox:
  - -109.2785359
  - 31.9025715
  - -109.278437
  - 31.9026665
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000518 — Rustler Park Fire Guard Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix addressing the judge's largest discrepancy; awaiting re-judge. Judge scores/verdict in JUDGE.md (stage-3).

## Evidence

1935-36 Rustler Park cabin: rectangular square-notched log, stone foundation, high gable wood shingle, stone steps west to small stone/concrete porch, panelled door 1 pane, 6-pane tip-hinged windows double/single, later shower projection south shed roof (Section 7; photo 1 is barn, cabin from text). Complex of 4, modelled cabin only.

## Match decision

Chosen GERS `1d12843d-be5e-42cd-a00e-84c14a1eb4a0` v1, score 21.8, dist 18.2 m,
area 78.8 m², sources OpenStreetMap, name None.
chose middle 78.8m2 at 18.2m as cabin (bunkhouse west, barn east 157m2 per text layout); rejected marginally nearer 62.9m2 west building as bunkhouse. Identity: identity_held: layout-based assignment; complex, cabin only.
Anchor = footprint ring vertex-mean (-109.27848703, 31.90261004), never the NRHP point
([-109.278595957, 31.902818680000053]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.7×10.4 m block on footprint axes
   (u at -176.6°, front at +v), roof form per evidence (gable_u).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.42, 0.3, 0.2, 1], roof [0.38, 0.34, 0.3, 1], accent [0.25, 0.22, 0.2, 1],
   texture log.
5. Fix round (stage-5, = candidate): stone porch enlarged with cheek walls and wide stone steps; shower projection given walls, own back-wall window and clearer shed roof; paired 6-pane tip-hinged side windows; taller stone foundation. Layout-based identity remains unverified, cabin only. Regression check vs stage-3: openings sit on modelled walls, window/bay rhythm kept regular, no complexity added without evidence; identity/footprint flags unchanged where noted.

Heights eave 3.1 m / total 5.6 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 93000518 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: layout-based cabin assignment is unverified and the cabin itself is text-only (photo 1 is the barn); shower projection and stone porch are weak
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Log walls, high gable and stone foundation band follow Section 7. Identity rests on rejecting the nearer west building as bunkhouse, which needs verification. Small stone/concrete porch, tip-hinged window pattern and south shed-roof shower projection do not read clearly.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Windows regular; no dormer/chimney invention, porch silhouette under-modelled.

## Re-judge (stage-5, independent)

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: layout-based cabin assignment unverified and cabin is text-only (photo 1 is barn); complex cabin only
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered via pipeline/render_gltf_png.py and compared with rounds/stage-3.gltf render, prior JUDGE.md, README evidence/match, and cache-az3-1 nomination text/photo sheets. Render painter triangulation can clip openings and textured wall base colour is not shown, so materials judged also from palette/texture in README/sculpt.py.

Critique: Stone porch enlarged with cheek walls/wide steps, shower projection with walls/window/shed roof, paired 6-pane tip-hinged windows and taller stone foundation now follow Section 7 log-cabin description. Identity rests on rejecting nearer west building as bunkhouse; footprint fit capped until verified.

Regression/detail check: vs stage-3: porch/shower silhouettes clearer, windows paired/regular, no dormer/chimney invention. No regression.
