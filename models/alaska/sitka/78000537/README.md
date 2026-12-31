---
nrhp_ref: '78000537'
name: See House
state: alaska
county: Sitka
city: Sitka
address: 611 Lincoln St.
gers_id: 6b17d76a-a64e-4bff-8996-86d2dea1c760
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: none'
lon: -135.32833924615386
lat: 57.051801999999995
eave_height_m: 6.8
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000537.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000537.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000537
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  footprint_problem: none
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: none'
  sculptor_agent: tranche-e sculptor
  judge_agent: d583e4d2-cdba-44df-9f89-068dd7e77bb1
  fix_agent: dfb60357-7d28-4e7a-a4c4-618092454f28
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -135.32833924615386
  lat: 57.051801999999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000200a664c81ea60c0fe7bf0daa5864c405251ab9e82ea60c0161ae31ea6864c40b7baf7cb82ea60c0cbea67fba1864c40edfe678382ea60c054724eeca1864c401487229382ea60c0842a357ba0864c40a801de5d82ea60c08a2f2471a0864c40706a566c82ea60c01419671d9f864c4070253b3682ea60c0855e7f129f864c4068469ad380ea60c01ac231cb9e864c40328ffcc180ea60c066b56565a0864c40200d028680ea60c0ae7bd058a0864c4056968d7380ea60c06ce22e0ca2864c407336d37381ea60c0e3885a3fa2864c40200a664c81ea60c0fe7bf0daa5864c40
  bbox:
  - -135.3284664
  - 57.051721
  - -135.3281801
  - 57.0519446
publishable: false
---

# 78000537 - See House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.9 (massing/openings/features/materials/footprint 3.0/2.5/3.0/3.0/3.0), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'almost irregular rectangle, with bays jutting out'; 'appearance of a Gothic mansion, lightened by large windows'
- 'roof... series of broken line forms, hips at east and west ends, and a gable facing the (south) front'; shingle siding, heavy window frames
- Photo: dark shingled 2.5-story house, front gable, bay windows, stone foundation, white-trimmed windows

## Match decision

named See House 279m2 at 37m chosen; point-in-footprint 652m2 Betty Eliason Child Care is the neighboring building, explicitly rejected
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 2.5-story main block with front gable wing, hip ends.
2. Openings: large white-trimmed windows, front bay, side entry.
3. Materials: dark shingles, stone base, chimney.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.38, 0.32, 0.27, 1], roof [0.3, 0.29, 0.28, 1], accent [0.88, 0.87, 0.83, 1], texture shingle. Eave 6.4m, total 9.8m.

## Gaps

- Irregular footprint simplified to main+front-gable blocks; broken-line roof approximated hip+gable

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent d583e4d2-cdba-44df-9f89-068dd7e77bb1): massing/openings/features/materials/footprint 2.5 / 2.5 / 2.5 / 3.0 / 3.0, mean 2.70, HELD, footprintProblem `none`.

Stage 5 fix 2026-12-30 (fix agent dfb60357-7d28-4e7a-a4c4-618092454f28, did not judge): front elevation rebuilt: projecting front gable block taller than main hip, two-storey bay windows with large white-trimmed glazing on gable face and main front, broken-line hip/gable roof, stone foundation (accent = stone, glazing roof mat); proud openings, panelized walls, wall baseColorFactor (dark shingle).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.9 (massing/openings/features/materials/footprint 3.0/2.5/3.0/3.0/3.0), footprintProblem `none`.
