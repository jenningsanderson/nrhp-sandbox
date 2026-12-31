---
nrhp_ref: '87000750'
name: Saxon, Harry, House
state: arizona
county: cochise
city: Willcox
address: 308 S. Haskell
gers_id: b1b4e400-5832-48c0-b883-7675e9c82e95
overture_version: 1
status: held
held_reason: 'identity_held: size-based reassignment, nearest merged rejected'
lon: -109.83426717
lat: 32.25045427
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000750.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000750.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000750
sculpt: sculpt.py
anchor:
  lon: -109.83426717
  lat: 32.25045427
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000008c3256c64755bc00f1a0b54102040403dbc427a65755bc080a1a245112040407ebf3d7466755bc09aefe0270e2040404ab54fc763755bc09be1abc20b204040c735f40563755bc082ad122c0e204040c746c5a464755bc01034b09f0f20404008c3256c64755bc00f1a0b5410204040
  bbox:
  - -109.8343783
  - 32.2503589
  - -109.8341689
  - 32.2505271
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
  held_reason: 'identity_held: size-based reassignment, nearest merged rejected'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000750 — Saxon, Harry, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

ca.1920 Bungalow adobe/stucco, 1.5 story, 40x50 ft, medium gable 1 exterior chimney, projecting eaves wood-shingle gable pediment, moulded trim lugsills, central panel door, open platform veranda turned posts (inventory form + photo; Text not digitized).

## Match decision

Chosen GERS `b1b4e400-5832-48c0-b883-7675e9c82e95` v1, score 25.4, dist 14.6 m,
area 178.6 m², sources OpenStreetMap, name None.
REJECTED nearest 394.5m2 merged at 9.7m; chose 178.6m2 at 14.6m matching 40x50ft. Identity: identity_held: size-based reassignment.
Anchor = footprint ring vertex-mean (-109.83426717, 32.25045427), never the NRHP point
([-109.83441565399994, 32.25029970800006]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.4×11.9 m block on footprint axes
   (u at 152.3°, front at +v), roof form per evidence (gable_u).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.87, 0.8, 0.68, 1], roof [0.38, 0.34, 0.3, 1], accent [0.25, 0.22, 0.2, 1],
   texture stucco.

Heights eave 3.6 m / total 6.0 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 87000750 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 4/3.5/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: wood-shingle gable pediment and turned veranda posts not legible; identity is size-based reassignment
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Medium gable, projecting eaves, open platform veranda, exterior chimney and stucco bungalow mass match the inventory/photo. Chosen footprint area converges on 40x50 ft after rejecting the merged nearest footprint. Side openings are sparse.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Windows regular; chimney/veranda silhouette plausible, no invented signage.
