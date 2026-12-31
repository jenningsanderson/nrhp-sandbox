---
nrhp_ref: '81000330'
name: U.S. Post Office
state: mississippi
county: montgomery
city: Winona
address: 306 Summit St.
gers_id: db035216-c627-471c-8250-4f4be648f4a8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.7299925
lat: 33.4827325
eave_height_m: 5.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000330.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000330.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000330
sculpt: sculpt.py
anchor:
  lon: -89.7299925
  lat: 33.4827325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000009bb7a0adb96e56c0aace0fc8cabd4040b857e6adba6e56c0153d4bebcabd4040becf02feba6e56c02a64f899c4bd404066e9f989b96e56c0b3bdcc66c4bd404001e20918b86e56c0d1d67734c4bd4040a2dc6c62b76e56c060634d1bc4bd404073e5a210b76e56c0392dd38acabd4040d7344af2b76e56c0bcdddca9cabd4040dd3939e8b76e56c0b0b95972cbbd4040af76b92db66e56c03f181d35cbbd4040146dd800b66e56c0785270c2cebd404061bfcc1cb76e56c0cc7edde9cebd4040f6acb541b76e56c09e34c3fccbbd4040a899a4e8b76e56c0e5284014ccbd4040841fe6dcb76e56c002b27c02cdbd40401807978eb96e56c0de93e23ecdbd40409bb7a0adb96e56c0aace0fc8cabd4040
  bbox:
  - -89.7301631
  - 33.4825472
  - -89.7298586
  - 33.482877
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 60ea0aee-f6e9-49e4-a44f-a7582ef0252f
  judge_agent: 971fcd15-1400-4d33-8ab3-f410b13b5b2a
  fix_agent: 1a78643c-29fe-4844-896e-a7d66cc4d6eb
  rejudge_agent: 31b52b17-f9a3-48c0-95a6-f7add1207046
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000330 — U.S. Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (= candidate, materials/refinement);
`rounds/render.png` rendered for sculptor check.
Status held: stage-5 fix done, awaiting independent re-judge; footprint includes rear platform, anchor skewed. Judge scores/verdict in JUDGE.md (HELD).

## Evidence

1932 Colonial Revival post office, brick with basement + wide double-course limestone water table, limestone steps, 1 full story + limestone frieze/cornice + brick parapet, tile mansard roof concealing mezzanine with recessed dormers corresponding to bays; street facade 5 bays window-window-door-window-window, portico 2 limestone Corinthian columns in antis + architrave + modillioned pediment, pilasters flanking door, leaded eagle transom (simplified); 12/12 double-hung windows limestone lintels + flat brick arches with keystones, limestone panels above; E/W facades 6 bays each; rear north mailing vestibule/platform; corner quoins. Text+Photos PDF read/viewed.

## Match decision

db035216 score 108.2 point-in-footprint, named 'Winona Post Office'; outline 28.3x36.5 m includes rear vestibule/platform skewing vertex-mean anchor north, main block modeled centered, anchor unverified. Chosen GERS `db035216-c627-471c-8250-4f4be648f4a8` v2 (Overture 2026-12-16.0,
sources ['OpenStreetMap', 'Microsoft ML Buildings'], footprint area 605 m2). Anchor is the
footprint ring vertex-mean (-89.7299925, 33.4827325),
verified: false.

## Model

Frame u 25 m at 180 deg, v depth 17 m, principal facade
at +v. Eave 5.6 m, total 8.6 m from nomination description
and photo proportion (Overture ML height not used). Palette wall [0.46, 0.28, 0.24, 1],
roof [0.62, 0.36, 0.28, 1], accent [0.88, 0.84, 0.76, 1], texture brick.
Lettering/signage not modeled. Gaps and inference are flagged in the held
reason and match decision above; uncertainty is labeled, not smoothed.

## Stage 5 fix round

Independent judge (stage-4 gate) scored this HELD; largest discrepancy and fixes are in `JUDGE.md`. Stage 5 addresses it: tile mansard rebuilt as steep frustum above limestone frieze/cornice + brick parapet, recessed dormers aligned to bays; 2 Corinthian columns in antis + architrave/modillioned pediment attached to facade; 5-bay W-W-D-W-W facade, 6-bay sides, quoins, water table; rear vestibule/platform attached; openings dark-glazed. Regression/detail pass: window/bay rhythm kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. `candidate.gltf` == `rounds/stage-5.gltf` (hash-verified); `rounds/render.png` re-rendered. Still HELD awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — 81000330 U.S. Post Office (Montgomery County, Mississippi)

Judge: independent of sculptor (sculptor_agent 60ea0aee-f6e9-49e4-a44f-a7582ef0252f); did not sculpt.
Method: Sec.7/nomination text + NPS photos in nps-cache/tranche5-work (photos not digitized where noted), candidate.gltf rendered at azimuths 45/135/225/315 and compared; stage-1/2/3 regression + detail pass. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 2.5/3/2.5/3/2.5 = 2.70
Verdict: HELD
Largest discrepancy: Tile mansard becomes a huge hip roof swallowing walls, dormers tiny on slope; portico pediment is a flat slab on 2 columns detached from facade. Footprint includes rear vestibule/platform skewing anchor.
footprintProblem: too-big

## Fixes required
1. Mansard profile above limestone frieze/cornice + brick parapet, recessed dormers aligned to bays.
2. 2 Corinthian columns in antis + architrave/modillioned pediment attached; 5-bay facade W-W-D-W-W, 6-bay sides, quoins, water table; attach rear vestibule.

## Regression / detail pass
Window rhythm regular; dormer scale/placement detail defect. Stage tris 44/544/1226, candidate=stage-3.

## Independent re-judge — stage 5

Re-judge: independent, did not sculpt/judge/fix this model. Method: SKILL-main.md rubric (massing/roof, openings/bays, features, materials/color, footprint fit); README evidence + Sec.7/nomination text and NPS photos in nps-cache (not-digitized/text-embedded noted in README), stage-5 candidate rendered at azimuths 45/135/225/315 vs stage-3 az45 for regression/detail pass; painter-sort diagonal/X artefacts and untextured render walls not penalised, materials judged from palette/texture. candidate.gltf == rounds/stage-5.gltf (hash-verified in judge sheets). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3.5/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Footprint includes rear vestibule/platform skewing anchor; tile mansard frustum, bay-aligned dormers and attached Corinthian-in-antis pediment improve stage 3, but mansard still reads as a large hip roof swallowing walls and dormers are tiny.
footprintProblem: too-big

Regression / detail pass: No regression: 5-bay W-W-D-W-W and 6-bay sides regular, quoins/water table present, rear vestibule attached.
