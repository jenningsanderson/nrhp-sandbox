---
nrhp_ref: '87000748'
name: Crowley House
state: arizona
county: cochise
city: Willcox
address: 175 S. Railroad Ave.
gers_id: 0236bac2-6081-443f-8ec3-107520d409d7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.83067435
lat: 32.25075535
eave_height_m: 3.9
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000748.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000748.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000748
sculpt: sculpt.py
anchor:
  lon: -109.83067435
  lat: 32.25075535
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fcdf11152a755bc0ce8f1a6e1b2040406dc3cd4e2b755bc04d8f5ced1720404026906d7429755bc03cfc901216204040b6acb13a28755bc0bdfc4e9319204040fcdf11152a755bc0ce8f1a6e1b204040
  bbox:
  - -109.8307683
  - 32.2506736
  - -109.8305804
  - 32.2508371
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000748 — Crowley House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix addressing the judge's largest discrepancy; awaiting re-judge. Judge scores/verdict in JUDGE.md (stage-3).

## Evidence

ca.1883 Queen Anne wood-frame, 35x40 ft, L-shaped medium gable roof, gabled dormer, central chimney metal cap, boxed cornice, wood windows plain lintel, central recessed door 1 light blind transom, open porch turned posts wood brackets, clapboard corner boards, brick foundation (inventory form + photo).

## Match decision

Chosen GERS `0236bac2-6081-443f-8ec3-107520d409d7` v2, score 28.6, dist 11.4 m,
area 169.9 m², sources OpenStreetMap, Microsoft ML Buildings, name None.
nearest 169.9m2 at 11.4m vs 194.2m2 at 12.4m south: ambiguous pair, chose nearest; assumptive. Identity: identity_held: ambiguous pair.
Anchor = footprint ring vertex-mean (-109.83067435, 32.25075535), never the NRHP point
([-109.83080239599997, 32.250627148000035]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.8×12.3 m block on footprint axes
   (u at -120.8°, front at +v), roof form per evidence (gable_u).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.92, 0.9, 0.84, 1], roof [0.38, 0.34, 0.3, 1], accent [0.25, 0.22, 0.2, 1],
   texture clapboard.
5. Fix round (stage-5, = candidate): L-shaped plan modelled (main block + rear wing, open front-right notch with notch-wall window, separate wing gable, porch/dormer on main block, L-plan foundation). Ambiguous-pair identity remains assumptive. Regression check vs stage-3: openings sit on modelled walls, window/bay rhythm kept regular, no complexity added without evidence; identity/footprint flags unchanged where noted.

Heights eave 3.9 m / total 6.4 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 87000748 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: ambiguous pair of similar footprints 11.4 m vs 12.4 m away; chosen identity is assumptive and L-shaped plan is modelled as a rectangle
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Gabled roof, gabled dormer, central chimney, open porch on posts, clapboard and brick foundation band match the photo/inventory. L-shaped massing is not expressed. Identity needs ground/address verification before this can pass.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Window rhythm regular; dormer/chimney silhouette correct, no invented signage.

## Re-judge (stage-5, independent)

Final scores: 4/3.5/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: ambiguous pair of similar footprints (11.4 m vs 12.4 m); chosen identity assumptive
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered via pipeline/render_gltf_png.py and compared with rounds/stage-3.gltf render, prior JUDGE.md, README evidence/match, and cache-az3-1 nomination text/photo sheets. Render painter triangulation can clip openings and textured wall base colour is not shown, so materials judged also from palette/texture in README/sculpt.py.

Critique: L-shaped plan now genuinely modelled (main block, rear wing, open notch with window, separate wing gable, L foundation) with gabled dormer, central chimney, open porch and clapboard/brick foundation matching photo/inventory. Mean meets bar but footprint fit <3 on ambiguous identity, so HELD pending ground/address verification.

Regression/detail check: vs stage-3: major massing improvement without irregular windows; dormer/chimney/porch silhouette correct, no invented signage. No regression.
