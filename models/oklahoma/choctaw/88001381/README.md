---
nrhp_ref: '88001381'
name: Spencerville School Campus
state: oklahoma
county: choctaw
city: Spencerville
address: S of Spencerville
gers_id: 40c3593c-088c-4a63-b9b5-de82c4f87b80
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; stage-5 fix, awaiting re-judge; identity_held assumptive nearest;
  teacherage not modelled
lon: -95.35987
lat: 34.14193677
eave_height_m: 3.5
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001381.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001381.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001381
sculpt: sculpt.py
anchor:
  lon: -95.35987
  lat: 34.14193677
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001893fe5e0ad757c0bab99d222c1241403cf6b3580ad757c0c1cafcfe281241408c8bfe2b06d757c009bf791629124140d368723106d757c00729d3c32b1241402c7d8dc907d757c0a2ed98ba2b124140c03c64ca07d757c09c72e0302c1241401893fe5e0ad757c0bab99d222c124140
  bbox:
  - -95.360008
  - 34.1418761
  - -95.3597517
  - 34.1419736
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; stage-5 fix, awaiting re-judge; identity_held assumptive
    nearest; teacherage not modelled
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001381 — Spencerville School Campus

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge-fix round).
Status held: stage-3 judge 4/3.5/3.5/3.5/2.5 = 3.40 HELD; stage-5 fix applied, awaiting re-judge.

## Evidence (nomination description read; Photos PDF viewed, cache-ok3-2)

1936-37 WPA Spencerville School Campus, two buildings: classroom single story rectangular 75x30 ft with offset, untooled uncoursed native stone, tin gabled roof with one step, two of three doors recessed behind archways, south windows reduced with wood inserts/metal sash, concrete sills/lintels; teacherage 28x26 ft stone bungalow 150 ft NE not modelled (matched building only). Photo viewed: long stone school, row of south windows, entry steps, brick chimney.

## Match decision

Chosen GERS `40c3593c-088c-4a63-b9b5-de82c4f87b80` v2, score 25.9, dist 14.1 m,
area 234.6 m², sources OpenStreetMap, Microsoft ML Buildings. Score 25.9 dist 14.1 m area 235 m2, bbox 23.5x10.6 m vs classroom 22.9x9.1 m excellent size fit; nearest <=25 m assumptive, identity_held; campus second building flagged.
Anchor = footprint ring vertex-mean (-95.35987000, 34.14193677), never the NRHP point
(-95.36006948399995, 34.142088407000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0.8°,
   u -12.7..10.8 m, v -6.5..4.1 m), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

4. Judge gate (stage 4): 4/3.5/3.5/3.5/2.5 = 3.40 HELD — largest discrepancy: identity_held assumptive nearest and campus teacherage not modelled (matched building only, flagged); offset/step in tin gabled roof simplified.
5. Fix round (stage 5): south openings on offset wall planes, stepped tin roof in two gable sections with flashing, framed arched recessed doors, sill/lintel bands; teacherage still unmodelled (complex rule), identity_held unchanged. Regression check vs
   stage 3: openings regular/on wall planes, no complexity without evidence;
   identity/footprint flags above unchanged unless stated.

Heights eave 3.5 m / total 5.8 m from nomination
description and photo proportion. Palette wall [0.53, 0.43, 0.35, 1] roof [0.62, 0.63, 0.64, 1]
accent [0.9, 0.87, 0.8, 1], texture stone. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 88001381 Spencerville School Campus
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-2 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/3.5/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity_held assumptive nearest and campus teacherage not modelled (matched building only, flagged); offset/step in tin gabled roof simplified.
footprintProblem: complex
Critique: Classroom 75x30 ft size fit excellent (23.5x10.6 m bbox), long native-stone massing, arched recessed doors, south window row, entry steps and chimney match photo.
Regression/detail check: Windows/arched doors regular; chimney documented, no spurious dormers.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 4/3.5/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity_held and unmodelled teacherage (complex) unchanged; stepped tin roof/arched doors improved, footprint fit caps verdict.
footprintProblem: complex
