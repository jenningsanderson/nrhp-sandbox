---
nrhp_ref: '03000512'
name: Foreman, W.T., House
state: oklahoma
county: stephens
city: Duncan
address: 814 W. Oak Ave.
gers_id: 4c282114-4829-4fed-968b-1d313aa7683b
overture_version: 1
status: finished
held_reason: null
lon: -97.9578644
lat: 34.50384998
eave_height_m: 6.3
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000512.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000512.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000512
sculpt: sculpt.py
anchor:
  lon: -97.9578644
  lat: 34.50384998
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fd6a0e104c7d58c0ad18ae0e80404140ccacef0d4f7d58c0a16af46a804041405a95e93c4f7d58c0af3ec3407c4041408c53083f4c7d58c04fac53e57b404140fd6a0e104c7d58c0ad18ae0e80404140
  bbox:
  - -97.9579613
  - 34.503781
  - -97.9577675
  - 34.503919
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000512 — Foreman, W.T., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge-fix round).
Status held: stage-3 judge 3.5/3/3/3.5/4 = 3.40 HELD; stage-5 fix applied, awaiting re-judge.

## Evidence (nomination description read; Photos PDF viewed, cache-ok3-2)

1918 two-story blond brick Prairie School, low-pitched hipped asphalt roof, widely overhanging boxed eaves, dark brown brick stringcourse/dentils and foundation, one-story brick wrap-around porch full north front + quarter east with flat roof, solid brick porch walls, large brick porch supports with rectangular cut-outs, west brick interior chimney + shorter south chimney. Photo viewed: blond brick, flat porch roof, banded windows.

## Match decision

Chosen GERS `4c282114-4829-4fed-968b-1d313aa7683b` v1, score 55.0, dist 1.7 m,
area 236.5 m², sources OpenStreetMap. Score 55.0 dist 1.7 m area 237 m2, name-sim 'The Foreman Prairie House', margin 43; identity confident.
Anchor = footprint ring vertex-mean (-97.95786440, 34.50384998), never the NRHP point
(-97.95775395699997, 34.50391790000003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -4.2°,
   u -8.4..8.4 m, v -7.0..7.0 m), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

4. Judge gate (stage 4): 3.5/3/3/3.5/4 = 3.40 HELD — largest discrepancy: wrap-around flat-roof porch with solid brick walls/cut-out supports does not read; roof-edge fins/supports float and banded windows are generic grid.
5. Fix round (stage 5): openings on main wall planes with banded window groups; wrap porch (north + east quarter) with solid brick low walls and flat roof resting on large cut-out supports (no floating fins), dentil brackets/stringcourse/foundation. Regression check vs
   stage 3: openings regular/on wall planes, no complexity without evidence;
   identity/footprint flags above unchanged unless stated.

Heights eave 6.3 m / total 8.3 m from nomination
description and photo proportion. Palette wall [0.78, 0.66, 0.5, 1] roof [0.36, 0.32, 0.3, 1]
accent [0.42, 0.3, 0.22, 1], texture brick. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 03000512 Foreman, W.T., House
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-2 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: wrap-around flat-roof porch with solid brick walls/cut-out supports does not read; roof-edge fins/supports float and banded windows are generic grid.
footprintProblem: none
Critique: Two-story blond-brick Prairie massing, low hipped roof, wide boxed eaves, chimneys and named footprint (55.0, 1.7 m) fit; dark brick stringcourse/dentils coded.
Regression/detail check: Window grid regular; chimneys documented, floating porch supports are a detail regression.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: wrap porch now supported/readable; dentil/stringcourse detail still simplified.
footprintProblem: none
