---
nrhp_ref: '86003219'
name: Upper Windy Creek Ranger Cabin No. 7
state: alaska
county: Yukon-Koyukuk
city: Denali National Park & Preserve
address: 6 mi. W of Cantwell S of Windy Creek
gers_id: 16f0932c-d924-4b11-bb97-3fbbcfcbb2c7
status: finished
held_reason: null
lon: -149.026553
lat: 63.4359198
eave_height_m: 2.6
total_height_m: 4.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003219.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003219.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003219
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
  footprint_problem: none
  held_reason: null
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: 0e8b06e9
  rejudge_agent: 3ce678a7-b133-4b50-b2c9-e302124a650b
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.026553
  lat: 63.4359198
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e48409a3d9a062c0575aeb30cbb74f40eabaa6f6d8a062c062307f85ccb74f408212b067d9a062c07353b93fcdb74f40dbfb5415daa062c0687d25ebcbb74f40e48409a3d9a062c0575aeb30cbb74f40
  bbox:
  - -149.0266215
  - 63.4358884
  - -149.0264848
  - 63.4359512
publishable: true
---

# 86003219 - Upper Windy Creek Ranger Cabin No. 7

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/4.0), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- Peeled log cabin 12x14ft, medium gable roof corrugated steel over sod/poles, porch

## Match decision

named Windy Patrol Cabin 22.4m2/6.1x3.7m at 24.8m; documented 12x14ft peeled-log cabin + porch fits elongated footprint
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 12x14ft peeled-log cabin + porch.
2. Openings: windows, porch door.
3. Materials: peeled log, corrugated steel gable roof.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.52, 0.44, 0.34, 1], roof [0.55, 0.56, 0.55, 1], accent [0.2, 0.17, 0.14, 1], texture log. Eave 2.6m, total 4.0m.

## Gaps

- Porch end provisional

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

Porch opened: gable-extension roof on three posts, no pale infill/slab, rails + purlin ends; windows shrunk to photo scale.

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/4.0), footprintProblem `none`.

## Judge reviews

Independent judge 186a4403 scored stage 3 3.5/3/3/3.5/4 = 3.40, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/4.0), footprintProblem `none`.
