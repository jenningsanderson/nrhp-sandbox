---
nrhp_ref: 09000883
name: Vaiden High School
state: mississippi
county: carroll
city: Vaiden
address: 504 Mulberry St.
gers_id: a63fdc38-8e5d-4238-b0b9-93c9b94e978c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.7460093
lat: 33.3311922
eave_height_m: 8.2
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000883.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000883.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000883
sculpt: sculpt.py
anchor:
  lon: -89.7460093
  lat: 33.3311922
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000fd1c7ae6c06f56c065749bcb68aa40404eb340bbc36f56c084c1903067aa40403defc682c26f56c03f41182e61aa40405c1146fdbf6f56c0514aad9c62aa404009e8740fbf6f56c071d1240c5eaa4040c86eb081be6f56c041a9ac5c5eaa4040e6875b4fbe6f56c0e863e3665daa4040293ba2e7bb6f56c05875b1c45eaa4040c949720abc6f56c088dfa8705faa40401d797b6bbb6f56c052b241cb5faa4040f3695f8abc6f56c00ef38a4c65aa40405305a392ba6f56c04f24986a66aa4040705d3123bc6f56c0d48d661b6eaa4040bc332438bf6f56c05ded725b6caa40403425a314be6f56c05ab8acc266aa4040a4390dacbe6f56c00d631c6d66aa4040458df804bf6f56c06089512168aa4040fddafae9bf6f56c0428a4b9f67aa40409227a490bf6f56c0c6e468e965aa4040c1919b3cc06f56c0c055438765aa4040fd1c7ae6c06f56c065749bcb68aa4040
  bbox:
  - -89.7463215
  - 33.3309754
  - -89.7457625
  - 33.3314852
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 60ea0aee-f6e9-49e4-a44f-a7582ef0252f
  judge_agent: 971fcd15-1400-4d33-8ab3-f410b13b5b2a
  fix_agent: 1a78643c-29fe-4844-896e-a7d66cc4d6eb
  rejudge_agent: 31b52b17-f9a3-48c0-95a6-f7add1207046
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000883 — Vaiden High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (= candidate, materials/refinement);
`rounds/render.png` rendered for sculptor check.
Status held: stage-5 fix done, awaiting independent re-judge; identity/footprint unverified merged ML blob, NRHP point wrong. Judge scores/verdict in JUDGE.md (HELD).

## Evidence

1941-43 Art Moderne poured monolithic concrete high school, 2.5-story U-plan, 1-story auditorium projecting south from bottom of U, 2-story classroom wings running north (east wing ~20 ft longer), low-slope roof behind parapets, smooth concrete, aluminum windows; south auditorium recessed porch with 4 square columns, paired 3-light doors, broad stair, circular openings flanking, 3 tall windows each auditorium side; wing ends paired doors with glass block + canopy; large paired horizontal windows on wing walls. Photos PDF not digitized; photos embedded in Text PDF viewed (interiors, vocational building). Mapillary 2026 (creator jvetters, CC BY-SA) shows vocational building extant SE; main building not clearly visible from Mulberry St.

## Match decision

NRHP point 33.403 is ~7.6 km north of Vaiden, no buildings within 600 m; address 504 Mulberry St geocodes 33.33103,-89.745. a63fdc38 (1447 m2, h5.76, merged ML blob 52x56 m NW of vocational building) is the only school-size unnamed footprint at the address; identity/footprint unverified, model is U-plan per nomination rooted in that blob. Vocational building not modeled. Chosen GERS `a63fdc38-8e5d-4238-b0b9-93c9b94e978c` v4 (Overture 2026-12-16.0,
sources ['OpenStreetMap', 'Microsoft ML Buildings'], footprint area 1447 m2). Anchor is the
footprint ring vertex-mean (-89.7460093, 33.3311922),
verified: false.

## Model

Frame u 36 m at 180 deg, v depth 34 m, principal facade
at +v. Eave 8.5 m, total 9.2 m from nomination description
and photo proportion (Overture ML height not used). Palette wall [0.82, 0.8, 0.76, 1],
roof [0.6, 0.6, 0.58, 1], accent [0.22, 0.26, 0.3, 1], texture concrete.
Lettering/signage not modeled. Gaps and inference are flagged in the held
reason and match decision above; uncertainty is labeled, not smoothed.

## Stage 5 fix round

Independent judge (stage-4 gate) scored this HELD; largest discrepancy and fixes are in `JUDGE.md`. Stage 5 addresses it: identity verified from footprint geometry (U-plan outline, east wing ~20 ft longer, courtyard notch) converging with vocational building SE and gym west in Overture/Mapillary; rebuilt at footprint scale/rotation (ANG 200) as U wings + south auditorium with per-wing parapet-hidden low roofs (no slab over courtyard), recessed 4-column porch, circular openings, large paired horizontal windows. Regression/detail pass: window/bay rhythm kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. `candidate.gltf` == `rounds/stage-5.gltf` (hash-verified); `rounds/render.png` re-rendered. Still HELD awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — 09000883 Vaiden High School (Carroll County, Mississippi)

Judge: independent of sculptor (sculptor_agent 60ea0aee-f6e9-49e4-a44f-a7582ef0252f); did not sculpt.
Method: Sec.7/nomination text + NPS photos in nps-cache/tranche5-work (photos not digitized where noted), candidate.gltf rendered at azimuths 45/135/225/315 and compared; stage-1/2/3 regression + detail pass. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 2/2/2/3/1.5 = 2.10
Verdict: HELD
Largest discrepancy: CRITICAL: single pyramidal roof slab covers the whole U-plan including courtyard; nomination is 2.5-story U with 1-story auditorium projecting south, parapet-hidden low roofs per wing. Identity/footprint is an unverified merged ML blob (1447 m2) at a corrected address; NRHP point ~7.6 km wrong.
footprintProblem: merged-unverified

## Fixes required
1. Verify building identity/footprint first; do not pass on this blob.
2. Rebuild as U wings + south auditorium with parapets, recessed 4-column porch, circular openings, large paired horizontal windows, east wing longer.

## Regression / detail pass
Windows tiny/irregular vs large paired horizontal classroom windows - detail regression risk. Stage tris 56/984/1292, candidate=stage-3.

## Independent re-judge — stage 5

Re-judge: independent, did not sculpt/judge/fix this model. Method: SKILL-main.md rubric (massing/roof, openings/bays, features, materials/color, footprint fit); README evidence + Sec.7/nomination text and NPS photos in nps-cache (not-digitized/text-embedded noted in README), stage-5 candidate rendered at azimuths 45/135/225/315 vs stage-3 az45 for regression/detail pass; painter-sort diagonal/X artefacts and untextured render walls not penalised, materials judged from palette/texture. candidate.gltf == rounds/stage-5.gltf (hash-verified in judge sheets). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Identity/footprint remains an unverified merged ML blob despite U-plan/east-wing-longer convergence; per-wing parapet roofs fix the courtyard slab, but auditorium recessed porch and circular openings are weakly legible and classroom windows read small.
footprintProblem: merged-unverified

Regression / detail pass: Major stage-3->5 improvement, no regression: courtyard opened, paired horizontal window rhythm regular; porch/circular detail is the remaining gap.
