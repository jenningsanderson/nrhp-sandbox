---
nrhp_ref: '11000868'
name: Midway Methodist Church and Cemetery
state: mississippi
county: carroll
city: Vaiden
address: Cnty. Rd. 31
gers_id: 81711bba-2efa-4919-a960-8a0c6c1dcde8
overture_version: 4
status: finished
held_reason: null
lon: -89.8582813
lat: 33.3045313
eave_height_m: 4.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000868.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000868.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000868
sculpt: sculpt.py
anchor:
  lon: -89.8582813
  lat: 33.3045313
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000634bea5fed7656c090227c39fda64040d3e6ee29ef7656c07f5b66c7fca640402d770bc9ee7656c02df9e989f8a64040873b72ffec7656c03fc0fffbf8a64040634bea5fed7656c090227c39fda64040
  bbox:
  - -89.8583474
  - 33.3044598
  - -89.8582152
  - 33.3046028
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 60ea0aee-f6e9-49e4-a44f-a7582ef0252f
  judge_agent: 971fcd15-1400-4d33-8ab3-f410b13b5b2a
  fix_agent: 1a78643c-29fe-4844-896e-a7d66cc4d6eb
  rejudge_agent: 31b52b17-f9a3-48c0-95a6-f7add1207046
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000868 — Midway Methodist Church and Cemetery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (= candidate, materials/refinement);
`rounds/render.png` rendered for sculptor check.
Status held: stage-5 fix done, awaiting independent re-judge. Judge scores/verdict in JUDGE.md (HELD).

## Evidence

Mid-19th c. Greek Revival vernacular 1-story frame church, asbestos shingle siding over weatherboard, standing-seam metal gable roof, sandstone pier foundation raised; primary elevation south gable front with two symmetrically placed plank doors with concrete stoops, louvered vent in gable apex, broad cornice; east/west sides identical with 4 evenly spaced metal-frame windows; rear plain no openings, louvered vent; 18-ft ceiling. Cemetery west and restroom north not modeled. Text+Photos PDF read/viewed.

## Match decision

81711bba score 90.0 point-in-footprint; rectangle 12.3x15.8 m rotated ~8 deg, long axis N-S matching gable-front plan. Chosen GERS `81711bba-2efa-4919-a960-8a0c6c1dcde8` v4 (Overture 2026-12-16.0,
sources ['Microsoft ML Buildings'], footprint area 148 m2). Anchor is the
footprint ring vertex-mean (-89.8582813, 33.3045313),
verified: true.

## Model

Frame u 10.3 m at -171.6 deg, v depth 14.5 m, principal facade
at +v. Eave 4.6 m, total 7.4 m from nomination description
and photo proportion (Overture ML height not used). Palette wall [0.78, 0.79, 0.76, 1],
roof [0.7, 0.72, 0.74, 1], accent [0.3, 0.32, 0.34, 1], texture asbestos-shingle.
Lettering/signage not modeled. Gaps and inference are flagged in the held
reason and match decision above; uncertainty is labeled, not smoothed.

## Stage 5 fix round

Independent judge (stage-4 gate) scored this HELD; largest discrepancy and fixes are in `JUDGE.md`. Stage 5 addresses it: piers shrunk to sandstone scale, floor lowered, eave overhang reduced; twin plank doors + stoops legible; louvered apex vents front/rear; 4 evenly spaced side windows, plain rear. Regression/detail pass: window/bay rhythm kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. `candidate.gltf` == `rounds/stage-5.gltf` (hash-verified); `rounds/render.png` re-rendered. Still HELD awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — 11000868 Midway Methodist Church and Cemetery (Carroll County, Mississippi)

Judge: independent of sculptor (sculptor_agent 60ea0aee-f6e9-49e4-a44f-a7582ef0252f); did not sculpt.
Method: Sec.7/nomination text + NPS photos in nps-cache/tranche5-work (photos not digitized where noted), candidate.gltf rendered at azimuths 45/135/225/315 and compared; stage-1/2/3 regression + detail pass. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/2.5/3/3.5 = 3.00
Verdict: HELD
Largest discrepancy: Building floats on oversized black pier cubes with excessive roof overhang; photo/Sec.7 is a low raised sandstone-pier church, twin plank doors + stoops on south gable front, louvered apex vent, 4 windows each side.
footprintProblem: none

## Fixes required
1. Shrink piers to sandstone scale, lower floor, reduce eave overhang.
2. Make twin front doors/stoops and louvered vents legible; 4 evenly spaced side windows, plain rear.

## Regression / detail pass
Side-window rhythm regular; X-braced cream openings read wrong vs metal-frame windows. Stage tris 14/262/590, candidate=stage-3.

## Independent re-judge — stage 5

Re-judge: independent, did not sculpt/judge/fix this model. Method: SKILL-main.md rubric (massing/roof, openings/bays, features, materials/color, footprint fit); README evidence + Sec.7/nomination text and NPS photos in nps-cache (not-digitized/text-embedded noted in README), stage-5 candidate rendered at azimuths 45/135/225/315 vs stage-3 az45 for regression/detail pass; painter-sort diagonal/X artefacts and untextured render walls not penalised, materials judged from palette/texture. candidate.gltf == rounds/stage-5.gltf (hash-verified in judge sheets). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 4/3.5/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: Gable-apex vents read square rather than louvered and eave overhang is still broad; otherwise twin plank doors/stoops, sandstone-scale piers, lowered floor and 4-window sides match Sec.7/photo.
footprintProblem: none

Regression / detail pass: No regression: side-window rhythm regular, rear plain; stage-5 pier/overhang fixes landed without added complexity.
