---
nrhp_ref: '87000744'
name: Soto, Pablo, House
state: arizona
county: cochise
city: Willcox
address: 108 E. Stewart
gers_id: 20cba8c9-57c4-4c97-b06b-60a821cb3369
overture_version: 1
status: held
held_reason: 'identity_held: size-based reassignment, point-in merged footprint rejected'
lon: -109.83159664
lat: 32.25336543
eave_height_m: 4.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000744.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000744.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000744
sculpt: sculpt.py
anchor:
  lon: -109.83159664
  lat: 32.25336543
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000001f2c634337755bc055a8c9e7702040406cf184b938755bc0493c8f407220404030eaa4083a755bc0f10236316e2040409b16612f39755bc0fe26b9686d204040d129238939755bc08d710f536c204040183845ec38755bc08db9c6c26b2040405a6f8a7d38755bc0ec8db51a6d2040401f2c634337755bc055a8c9e770204040
  bbox:
  - -109.8316671
  - 32.2532886
  - -109.831498
  - 32.2534867
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: size-based reassignment, point-in merged footprint
    rejected'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000744 — Soto, Pablo, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

ca.1880 Queen Anne, adobe/stucco, 45x35 ft, medium hipped gable with cross dormers, boxed cornice, 6/1 DH windows moulded trim, central door with 1 light + blind transom, open platform porch open rail, decorative fish-scale shingle (inventory form + photo).

## Match decision

Chosen GERS `20cba8c9-57c4-4c97-b06b-60a821cb3369` v1, score 35.4, dist 4.6 m,
area 165.8 m², sources OpenStreetMap, name None.
REJECTED point-in 376m2 merged footprint; chose 165.8m2 candidate 4.6m away matching 45x35ft house. Identity: identity_held: size-based reassignment.
Anchor = footprint ring vertex-mean (-109.83159664, 32.25336543), never the NRHP point
([-109.83161456399995, 32.25352129200007]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16×10 m block on footprint axes
   (u at 151.6°, front at +v), roof form per evidence (hip).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.87, 0.8, 0.68, 1], roof [0.38, 0.34, 0.3, 1], accent [0.92, 0.9, 0.84, 1],
   texture stucco.

Heights eave 4.2 m / total 6.8 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 87000744 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 4/3.5/4/3.5/3 = 3.60
Verdict: PASS
Largest discrepancy: fish-scale shingle ornament and moulded window trim not represented; identity is size-based reassignment
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Medium hipped roof, cross dormers, central-door/open platform porch with rail and stucco walls capture the Queen Anne house in the photo. Chosen 165.8 m2 footprint converges on 45x35 ft after rejecting the merged point-in footprint. Side elevations are plainer than documented.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Bay rhythm regular; dormers/chimney silhouette plausible, no signage or statue/spire confusion.
