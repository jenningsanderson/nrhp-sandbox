---
nrhp_ref: '86001141'
name: Gruninger, W. A., Building
state: arizona
county: mohave
city: Kingman
address: 424 Beale St.
gers_id: b31730e5-7401-447f-a825-13ea0e1217f9
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05191082
lat: 35.18924695
eave_height_m: 7.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001141.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001141.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001141
sculpt: sculpt.py
anchor:
  lon: -114.05191082
  lat: 35.18924695
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d0ed258d51835cc0ba049612389841405f1ed72b51835cc08d3ff61f3e984140b8c260a351835cc0813518343e98414017c5611f53835cc07b5e3b623e98414034c467a153835cc0964220973898414088669e5c53835cc0cbcbab84389841406a7b05b353835cc0ec6cc83f33984140be2374e151835cc0042560cf32984140d0ed258d51835cc0ba04961238984140
  bbox:
  - -114.0519836
  - 35.1890506
  - -114.0518293
  - 35.1894038
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001141 — Gruninger, W. A., Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

1921 two-story 20th-century commercial cast-in-place concrete front/brick rear painted, flat built-up roof flat parapet sides + front gable cornice, prism glass over doors/windows, glass display windows original wood, 2nd-floor bay windows (4 vertical lites), offset single door 1-lite wood frame + second-story entry door, 1-bay storefront flanked by 2 large fixed display windows, side 1/1 double-hung, rear addition. Form+photo read/viewed.

## Match decision

Chosen GERS `b31730e5-7401-447f-a825-13ea0e1217f9` v1, score 110.5, dist 0.0 m,
area 409.0 m², sources OpenStreetMap.
Named 'W. A. Gruninger Building' point-in score110.5 area409m2; footprint long/merged-looking vs form dims, flagged in held reason. Armour neighbour bd20 rejected here.
Anchor = footprint ring vertex-mean (-114.05191082, 35.18924695), never the NRHP point
(-114.05185738899996, 35.18918892800008). Identity confidence: defensible (point-in/name/score).

## Model / stages / palette / heights

1. Massing: footprint-rooted 38.4×11.7 m block on footprint axes (u at 84.1°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): one-bay storefront block delineated at centre (parapet, gable cornice, bay windows, display windows, prism glass) with long merged/rear addition lowered at both ends, side 1/1 rhythm. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 7.4 m / total 8.4 m from form stories + photo proportion.
Palette wall [0.82, 0.78, 0.7, 1] / roof [0.5, 0.48, 0.46, 1] / accent [0.36, 0.31, 0.26, 1], texture stucco, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 86001141 Gruninger, W. A., Building (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: 38.4 m long footprint stretches a one-bay storefront building into a blank warehouse bar
footprintProblem: merged

## Critique
Named point-in identity is strong and front gable cornice, prism glass, display windows and second-floor bay windows are attempted at the front, but most of the long elevation is blank and rear addition/merged length dominates. Bay rhythm fails along the sides.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 38.4 m merged length still stretches a one-bay storefront into a long blank warehouse bar
footprintProblem: merged

### Critique
One-bay storefront block delineated at centre with parapet, gable cornice, bay/display windows and prism glass, long merged/rear addition lowered at both ends and side 1/1 rhythm added. Named point-in identity is strong, but most of the long elevation remains blank and the rear/merged length dominates the documented building.

### Regression / detail check
Vs stage-3: storefront delineation is evidence-based and windows regular; lowered end roofs do not cure footprint fit. Cornice/bay silhouette at front checked, no signage lettering.
