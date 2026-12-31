---
nrhp_ref: '85003113'
name: Potter Section House
state: alaska
county: Anchorage
city: Anchorage
address: Off AK 1
gers_id: 2528e3fe-7e3f-4d67-aed0-47c6d46fb282
status: finished
held_reason: null
lon: -149.79689009999998
lat: 61.0519179
eave_height_m: 4.0
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003113.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003113.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003113
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  footprint_problem: one-of-several
  held_reason: null
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: d8a0a799
  rejudge_agent: 01bc377e-d08e-4625-8600-a605ccec0789
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.79689009999998
  lat: 61.0519179
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bbbabe6a80b962c06b52c02ca3864e40e66db6037fb962c0b1ca3b3da5864e40aac596d47fb962c04b411251a7864e407f129f3b81b962c005c99640a5864e40bbbabe6a80b962c06b52c02ca3864e40
  bbox:
  - -149.7970255
  - 61.0518547
  - -149.7967547
  - 61.0519811
publishable: true
---

# 85003113 - Potter Section House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. No render.png saved yet; tranche-level render check was by contact sheet/sample. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 3.5/4.0/3.5/3.5/3.5), footprintProblem `one-of-several`.

## Evidence (nomination Section 7, read; Photos viewed)

- 28x36ft 1.5-story frame shiplap section house, end entrances, two four-pane sash either side of main door, two windows above each door
- Photos: white gable-end house, central door with small gabled hood, symmetric windows, dark roof

## Match decision

point-in named Chugach State Park Headquarters footprint 103m2/11.7x8.9m, h4.40 (section house reuse); nomination has three contributing resources, house modeled, flagged one-of-several
footprintProblem: `one-of-several` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 1.5-story section house on named footprint.
2. Openings: end doors with windows above, side sash.
3. Materials: white shiplap, dark gable roof, door hood, chimney.

## Palette / heights

Wall [0.88, 0.87, 0.83, 1], roof [0.34, 0.33, 0.32, 1], accent [0.2, 0.22, 0.24, 1], texture clapboard. Eave 4.0m, total 6.4m.

## Gaps

- One-of-several: contributing outbuildings not modeled

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 3.40 (massing/openings/features/materials/footprint 3.5/3.5/3.0/3.5/3.5), footprintProblem `one-of-several`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Flat entry slab replaced with small gabled entry hoods on brackets over both end doors; four-pane sash muntins on side windows.

Unaddressed / still open: Other contributing resources not modelled — one-of-several kept explicit.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 3.5/4.0/3.5/3.5/3.5), footprintProblem `one-of-several`.
