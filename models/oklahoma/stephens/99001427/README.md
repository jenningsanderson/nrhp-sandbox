---
nrhp_ref: '99001427'
name: Duncan Public Library
state: oklahoma
county: stephens
city: Duncan
address: 301 N. 8th St.
gers_id: 127fde7b-abb1-4bff-930c-28ae23d2f94a
overture_version: 4
status: finished
held_reason: null
lon: -97.95663815
lat: 34.50541999
eave_height_m: 4.1
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001427.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001427.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001427
sculpt: sculpt.py
anchor:
  lon: -97.95663815
  lat: 34.50541999
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003b9226393b7d58c0181527adae4041405b5b1da5377d58c08fa7e507ae4041407313b534377d58c0b598e9a8b44041408f238c55397d58c02668380ab5404140faa8d08a397d58c06f3a13e4b14041409553f1353a7d58c0f2ea1c03b2404140770c34443a7d58c0db94e12eb1404140a088450c3b7d58c0dbc2f352b14041403b9226393b7d58c0181527adae404140
  bbox:
  - -97.9567397
  - 34.505311
  - -97.9564945
  - 34.5055249
publishable: true
footprint_problem: complex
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

# 99001427 — Duncan Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge-fix round).
Status held: stage-3 judge 3.5/2.5/3/3.5/4 = 3.30 HELD; stage-5 fix applied, awaiting re-judge.

## Evidence (nomination description read; Photos PDF viewed, cache-ok3-2)

1939 WPA Duncan Public Library, single-story L-plan buff brick Colonial Revival, side-gabled asphalt roof cornice returns, centered 13-ft pedimented east portico cameo tympanum, four round + two square Corinthian columns, wrought-iron balustrade, red brick steps, eight-panel door sidelights tripartite transom, east seven bays six 9/9 windows, south/north gable round-arch 9/9 sunburst + octagonal window + triangular vent. Photo viewed: buff brick gable end, regular 9/9 windows.

## Match decision

Chosen GERS `127fde7b-abb1-4bff-930c-28ae23d2f94a` v4, score 90.0, dist 0.0 m,
area 353.5 m², sources Microsoft ML Buildings. Score 90.0 point-in-footprint area 354 m2 bbox 22.5x20.2 m L-plan; identity confident.
Anchor = footprint ring vertex-mean (-97.95663815, 34.50541999), never the NRHP point
(-97.95664685299994, 34.50535127200004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 83.7°,
   u -10.8..11.7 m, v -12.0..8.2 m), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

4. Judge gate (stage 4): 3.5/2.5/3/3.5/4 = 3.30 HELD — largest discrepancy: east seven-bay facade windows float detached at right of block and pedimented portico with Corinthian columns/cameo tympanum barely reads.
5. Fix round (stage 5): east seven-bay facade/door/sidelights on main east wall; pedimented portico with 4 round + 2 square columns, balustrade, cameo disc on pediment, gable-end arch + octagonal disc windows on wall planes. Regression check vs
   stage 3: openings regular/on wall planes, no complexity without evidence;
   identity/footprint flags above unchanged unless stated.

Heights eave 4.1 m / total 7.0 m from nomination
description and photo proportion. Palette wall [0.76, 0.64, 0.5, 1] roof [0.34, 0.32, 0.31, 1]
accent [0.92, 0.9, 0.84, 1], texture brick. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 99001427 Duncan Public Library
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-2 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: east seven-bay facade windows float detached at right of block and pedimented portico with Corinthian columns/cameo tympanum barely reads.
footprintProblem: complex
Critique: Point-in L-plan footprint (90), single-story buff-brick Colonial Revival massing, side-gabled roof and regular 9/9 windows coded; gable round-arch/sunburst/octagonal details thin.
Regression/detail check: Windows regular but partly floating—detail regression; no spurious dormers/chimney.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: seven-bay facade/portico now on wall planes; Corinthian/cameo detail simplified, complex footprint noted.
footprintProblem: complex
