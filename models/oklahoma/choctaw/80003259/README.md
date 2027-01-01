---
nrhp_ref: '80003259'
name: Hugo Frisco Railroad Depot
state: oklahoma
county: choctaw
city: Hugo
address: N. A and Jackson Sts.
gers_id: 45766941-77cd-42da-a81b-6bf96700a6c4
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; stage-5 fix, awaiting re-judge; identity_held: size-convergence
  match, nearest rejected'
lon: -95.51541874
lat: 34.0122445
eave_height_m: 4.6
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003259.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003259.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003259
sculpt: sculpt.py
anchor:
  lon: -95.51541874
  lat: 34.0122445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000002f566d4fce057c0ec1bf3959b0141408fa67a32ffe057c016116a2b9b014140014eefe2fde057c0bb99d18f860141400845a973fbe057c0e5a2b5fd8601414038256ab3fbe057c0a7ee25e88a014140681fd03efbe057c09be447fc8a0141408b96f210fce057c04d7853db97014140fc935396fce057c00684d6c39701414002f566d4fce057c0ec1bf3959b014140
  bbox:
  - -95.515576
  - 34.011919
  - -95.5153348
  - 34.0125606
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; stage-5 fix, awaiting re-judge; identity_held: size-convergence
    match, nearest rejected'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003259 — Hugo Frisco Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge-fix round).
Status held: stage-3 judge 3.5/3/3/3/2.5 = 3.00 HELD; stage-5 fix applied, awaiting re-judge.

## Evidence (nomination description read; Photos PDF viewed, cache-ok3-2)

1914 Frisco depot, fireproof red brick/concrete with terra-cotta cap, 229x42 ft N-S, second level 166x42 ft set equidistant from ends, 35 ft high, vaguely Italianate; wooden canopies over large west (track-side) glass and east main entrance; upper windows canopied by slanted tile roofs; symmetrical low wide massing. Photo 1 viewed: long 2-story brick facade, tile pent roofs, diamond insets, central tiled entrance canopy.

## Match decision

Chosen GERS `45766941-77cd-42da-a81b-6bf96700a6c4` v4, score 14.7, dist 25.3 m,
area 1071.3 m², sources Microsoft ML Buildings. REJECTED nearest candidates east of point (215/139/42 m2, too small for 229-ft depot); chose 1071 m2 long footprint west, bbox length 69.9 m = 229 ft documented length, width incl. canopies. Score 14.7 dist 25.3 m; identity by size convergence, identity_held.
Anchor = footprint ring vertex-mean (-95.51541874, 34.01224450), never the NRHP point
(-95.51507175499995, 34.01215764500006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -83.9°,
   u -34.9..35.0 m, v -10.9..5.5 m), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

4. Judge gate (stage 4): 3.5/3/3/3/2.5 = 3.00 HELD — largest discrepancy: identity_held size-convergence match (14.7, 25.3 m, nearest rejected) and 35 ft two-level massing/canopies read as low long shed with floating canopy edges.
5. Fix round (stage 5): openings re-seated on wall planes (upper windows inside the 166-ft upper block), canopies sloped + column-supported, tile pent roofs sloped, diamond insets/base/cap bands added; identity_held size-convergence flag unchanged. Regression check vs
   stage 3: openings regular/on wall planes, no complexity without evidence;
   identity/footprint flags above unchanged unless stated.

Heights eave 4.6 m / total 10.7 m from nomination
description and photo proportion. Palette wall [0.55, 0.3, 0.24, 1] roof [0.45, 0.28, 0.2, 1]
accent [0.85, 0.8, 0.72, 1], texture brick. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 80003259 Hugo Frisco Railroad Depot
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-2 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: identity_held size-convergence match (14.7, 25.3 m, nearest rejected) and 35 ft two-level massing/canopies read as low long shed with floating canopy edges.
footprintProblem: none
Critique: 229 ft length matches footprint bbox, second level set in from ends, tile pent roofs over upper windows and red-brick/terra-cotta palette coded; diamond insets/Italianate detail thin.
Regression/detail check: Windows/canopies regular along length; no spurious dormers/spire.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity_held size-convergence match unchanged; canopy/two-level massing now supported/sloped but Italianate detail still thin.
footprintProblem: none
