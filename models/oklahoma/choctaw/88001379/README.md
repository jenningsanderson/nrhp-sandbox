---
nrhp_ref: '88001379'
name: Hugo Public Library
state: oklahoma
county: choctaw
city: Hugo
address: E. Jefferson St.
gers_id: 8dbc65fa-5445-4bf3-9e1d-8a80e70728ae
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.51094975
lat: 34.00851027
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001379.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001379.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001379
sculpt: sculpt.py
anchor:
  lon: -95.51094975
  lat: 34.00851027
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007a692f47b4e057c06c3eae0d15014140b63cc560b4e057c04a18175811014140c32165d5b1e057c02770462811014140e73fff98b1e057c02ecc9df419014140219a2fe5b2e057c00a80f10c1a014140b03d0edeb2e057c0da3dd4111b014140df008e98b4e057c0876d8b321b014140f16b7fc2b4e057c0d179e816150141407a692f47b4e057c06c3eae0d15014140
  bbox:
  - -95.5110327
  - 34.0083361
  - -95.5108397
  - 34.0086425
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001379 — Hugo Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge-fix round).
Status held: stage-3 judge 3/2.5/3/3/2.5 = 2.80 HELD; stage-5 fix applied, awaiting re-judge.

## Evidence (nomination description read; Photos PDF viewed, cache-ok3-2)

1936-37 WPA Hugo Public Library, single story irregular, greatest extent 53x75 ft, uncut uncoursed native stone, gabled roof with intersecting gables/valleys, metal casement windows singly and by twos, concrete sills/lintels, front entry gabled porch on uncut-stone columns, exterior chimney on west wall. Photo viewed: L-shaped stone building, cross gable, stone chimney at end.

## Match decision

Chosen GERS `8dbc65fa-5445-4bf3-9e1d-8a80e70728ae` v4, score 39.4, dist 0.6 m,
area 506.3 m², sources Microsoft ML Buildings. Score 39.4 dist 0.6 m area 506 m2; armory footprint is the 1468 m2 neighbour east, not this. Bbox 33x17 m exceeds 53x75 ft extent, likely merged addition; identity confident, footprint oversize flagged.
Anchor = footprint ring vertex-mean (-95.51094975, 34.00851027), never the NRHP point
(-95.51084598699998, 34.00836729500003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 87.4°,
   u -18.9..14.3 m, v -9.7..7.4 m), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

4. Judge gate (stage 4): 3/2.5/3/3/2.5 = 2.80 HELD — largest discrepancy: footprint bbox 33x17 m exceeds 53x75 ft extent (merged addition); intersecting gables/valleys and gabled entry porch on stone columns barely read.
5. Fix round (stage 5): constrained to documented 53x75 ft extent excluding merged addition; intersecting gables/valleys legible, paired casements + concrete sill/lintel bands, gabled porch on stone columns, openings on wall planes. Regression check vs
   stage 3: openings regular/on wall planes, no complexity without evidence;
   identity/footprint flags above unchanged unless stated.

Heights eave 3.6 m / total 6.2 m from nomination
description and photo proportion. Palette wall [0.5, 0.42, 0.35, 1] roof [0.3, 0.28, 0.27, 1]
accent [0.88, 0.85, 0.78, 1], texture stone. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 88001379 Hugo Public Library
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-2 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: footprint bbox 33x17 m exceeds 53x75 ft extent (merged addition); intersecting gables/valleys and gabled entry porch on stone columns barely read.
footprintProblem: merged
Critique: Irregular single-story stone massing, cross-gabled roof and exterior chimney match photo; metal casements singly/by twos sparse, concrete sills/lintels thin.
Regression/detail check: Windows regular where present; chimney documented, no spurious dormers.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3/3.5/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: merged footprint unchanged; documented extent, cross-gables and stone-column porch now read.
footprintProblem: merged
