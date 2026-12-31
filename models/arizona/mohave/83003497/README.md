---
nrhp_ref: '83003497'
name: Big House
state: arizona
county: mohave
city: Moccasin
address: Main Rd.
gers_id: 3759a3d2-18a7-4b39-8608-cbff5777d02f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.760536
lat: 36.90954333
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003497.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003497.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003497
sculpt: sculpt.py
anchor:
  lon: -112.760536
  lat: 36.90954333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000d2ec2b9ab305cc005dcf3fc69744240c03456acab305cc0b0b783c76d74424012899d84ad305cc051af4ad86d74424060820992ad305cc01114e40c6a7442400d2ec2b9ab305cc005dcf3fc69744240
  bbox:
  - -112.7605939
  - 36.9094845
  - -112.7604781
  - 36.9096022
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003497 — Big House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

c.1875 vernacular 1.5-story wood-frame double-pen house 38x33ft, three upper flush-wall 'Dixie' gabled dormers, five-bay screened porch east (hip corrugated-metal roof, screened sections over tongue-and-groove band) wrapping north, shed addition rear, wood-shingle roof, central corbelled brick chimney, 1/1 sash, batten doors, clapboard east/shiplap south, bedroom ell board-and-batten. Photos 1+3 viewed.

## Match decision

Chosen GERS `3759a3d2-18a7-4b39-8608-cbff5777d02f` v4, score 18.3, dist 21.7 m,
area 128.3 m², sources Microsoft ML Buildings.
Nearest candidate 128.3m2 (12.8x10m vs 38x33ft=11.6x10.1m) dist21.7m score18.3: size convergence, assumptive nearest<=25m, identity_held.
Anchor = footprint ring vertex-mean (-112.76053600, 36.90954333), never the NRHP point
(-112.76027153599995, 36.90970374400007). Identity confidence: held/assumptive — flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.8×10.0 m block on footprint axes (u at 88.7°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): five-bay screened porch completed and wrapped around the north side with screens over the tongue-and-groove band, flush-wall Dixie dormer fronts with gable caps, clapboard coursing. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 3.6 m / total 6.4 m from form stories + photo proportion.
Palette wall [0.85, 0.83, 0.78, 1] / roof [0.5, 0.46, 0.42, 1] / accent [0.35, 0.3, 0.25, 1], texture clapboard, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 83003497 Big House (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: five-bay screened porch wrapping east/north and flush-wall Dixie dormer detail are simplified
footprintProblem: none

## Critique
Three dormers, central corbelled chimney, porch hip roof and rear shed addition give a recognisable 1.5-story double-pen house; size convergence is good but match is assumptive nearest at 21.7 m, identity held. Screened sections over tongue-and-groove band and clapboard/shiplap distinction are missing.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: assumptive identity (nearest 21.7 m) and plain clapboard/shiplap material; screened porch still weakly legible in render
footprintProblem: none

### Critique
Five-bay screened porch completed and wrapped north with screens over the tongue-and-groove band, flush-wall Dixie dormer fronts with gable caps and clapboard coursing strengthen a recognisable 1.5-story double-pen house with three dormers and central corbelled chimney. Size convergence is good but identity stays held/assumptive.

### Regression / detail check
Vs stage-3: improvement without window irregularity; dormer/porch/chimney silhouette checked against photos. Coursing bands are evidence-based, not complexity for its own sake.
