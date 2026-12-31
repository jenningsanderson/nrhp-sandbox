---
nrhp_ref: '87000743'
name: Johnson--Tillotson House
state: arizona
county: cochise
city: Willcox
address: 124 N. Curtis
gers_id: 53c37505-0ecc-4100-81f7-216fb80fe486
overture_version: 1
status: held
held_reason: 'identity_held: size-based reassignment, point-in merged library footprint
  rejected'
lon: -109.83360423
lat: 32.2536302
eave_height_m: 4.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000743.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000743.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000743
sculpt: sculpt.py
anchor:
  lon: -109.83360423
  lat: 32.2536302
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000096e1896a5b755bc0bda200f6762040406105aee158755bc077ce609d74204040df85522058755bc06aa4a5f276204040dec199a95a755bc0b078454b7920404096e1896a5b755bc0bda200f676204040
  bbox:
  - -109.8337046
  - 32.2535588
  - -109.8335038
  - 32.2537016
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: size-based reassignment, point-in merged library footprint
    rejected'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000743 — Johnson--Tillotson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

c.1900 Western Colonial Revival, 1.5 story, 50x35 ft, adobe/stucco, high hipped gable roof, boxed cornice, 1/1 DH windows plain lintel, off-center panel door, recessed platform porch without rail, chimneys offset (inventory form + photo; Text is Section 8 addendum only).

## Match decision

Chosen GERS `53c37505-0ecc-4100-81f7-216fb80fe486` v1, score 16.2, dist 23.8 m,
area 149.0 m², sources OpenStreetMap, name None.
REJECTED point-in 'Elsie S. Hogan Community Library' 745m2 merged footprint (far larger than 50x35ft house); chose 149m2 candidate 23.8m away by size convergence. Identity: identity_held: size-based reassignment, verify on ground.
Anchor = footprint ring vertex-mean (-109.83360423, 32.25363020), never the NRHP point
([-109.83384466099994, 32.253451692000056]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.6×9.0 m block on footprint axes
   (u at -28.5°, front at +v), roof form per evidence (hip).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.87, 0.8, 0.68, 1], roof [0.38, 0.34, 0.3, 1], accent [0.25, 0.22, 0.2, 1],
   texture stucco.

Heights eave 4.4 m / total 7.0 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 87000743 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 4/3.5/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: recessed porch is only a platform slab, without its roof/posts, and identity is a size-based reassignment
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
High hipped roof, 1.5-storey stucco mass, offset chimneys and regular 1/1-type openings match the inventory/photo. Footprint area converges on 50x35 ft after rejecting the merged library footprint, but identity remains unverified on the ground. Dormer is plausible yet weakly evidenced.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Openings regular, no overlapping-window regression; chimney silhouette correct, no invented signage.
