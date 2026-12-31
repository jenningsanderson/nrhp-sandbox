---
nrhp_ref: '94000077'
name: Smith--Beck House
state: arizona
county: cochise
city: Benson
address: 425 Huachuca St.
gers_id: 55ef5d59-f1b1-4f70-9355-2c5b9c9f76cc
overture_version: 4
status: held
held_reason: 'identity_held: assumptive nearest 18.4m'
lon: -110.2970793
lat: 31.96491788
eave_height_m: 3.7
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000077.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000077.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000077
sculpt: sculpt.py
anchor:
  lon: -110.2970793
  lat: 31.96491788
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006aad1ee601935bc0bb96355607f73f40692e81a504935bc0ea2e3f2608f73f405d3baccb04935bc0ab0fda6102f73f405eba490c02935bc053f8229001f73f406aad1ee601935bc0bb96355607f73f40
  bbox:
  - -110.2971677
  - 31.9648676
  - -110.2969909
  - 31.9649681
publishable: false
footprint_problem: none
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
  held_reason: 'identity_held: assumptive nearest 18.4m'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000077 — Smith--Beck House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

pre-1900 Colonial Revival: 1330 sq ft, boxed-eave pyramidal roof main portion, three ventilated gable dormers 6-light fixed boxed eaves, hipped extension east kitchen, central panel door leaded glass, 6/1 DH windows, wrap-around veranda turned posts wood-shingle roof, clapboard, brick fireplace (Section 7 + photo).

## Match decision

Chosen GERS `55ef5d59-f1b1-4f70-9355-2c5b9c9f76cc` v4, score 21.6, dist 18.4 m,
area 155.3 m², sources Microsoft ML Buildings, name None.
nearest 155.3m2 at 18.4m vs 185.1m2 at 19.7m; chose nearest/size, assumptive. Identity: identity_held: assumptive nearest.
Anchor = footprint ring vertex-mean (-110.29707930, 31.96491788), never the NRHP point
([-110.29709351399998, 31.965130285000043]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.9×9.8 m block on footprint axes
   (u at 175.1°, front at +v), roof form per evidence (pyramid).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.92, 0.9, 0.84, 1], roof [0.38, 0.34, 0.3, 1], accent [0.25, 0.22, 0.2, 1],
   texture clapboard.

Heights eave 3.7 m / total 6.6 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 94000077 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 3.5/3.5/4/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: wrap-around veranda and east hipped kitchen extension are only partially expressed; identity is assumptive nearest
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Pyramidal roof, three ventilated gable dormers, chimney, veranda on posts and clapboard walls capture the Colonial Revival house. Nearest footprint also converges on documented size. Leaded-glass door and 6/1 sash detail are simplified.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Dormer/window rhythm regular; chimney/dormer silhouette correct, no regression.
