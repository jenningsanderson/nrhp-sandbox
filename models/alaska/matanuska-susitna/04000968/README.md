---
nrhp_ref: '04000968'
name: Tryck, Blanche and Oscar, House
state: alaska
county: Matanuska-Susitna
city: Wasilla
address: North Knik St., bet. the Parks Hwy/Alaska RR and E. Herning Ave.
gers_id: 018c55fa-14f4-48ed-804f-543f9381338f
status: finished
held_reason: null
lon: -149.44392495
lat: 61.581364699999995
eave_height_m: 3.0
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000968.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000968.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000968
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: null
  sculptor_agent: tranche-f sculptor
  judge_agent: null
  fix_agent: ba8df94a-da35-4289-a3af-9b282f7c436c
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.44392495
  lat: 61.581364699999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000608f2edb33ae62c05fcbd01d69ca4e401eceb2dd33ae62c0c9bd0a3a6bca4e40d9f8026935ae62c022c154336bca4e401aba7e6635ae62c0b8ce1a1769ca4e40608f2edb33ae62c05fcbd01d69ca4e40
  bbox:
  - -149.4440198
  - 61.5813321
  - -149.4438301
  - 61.5813973
publishable: true
---

# 04000968 - Tryck, Blanche and Oscar, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.8 (massing/openings/features/materials/footprint 4.0/4.0/3.5/3.5/4.0), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'single story, frame house with a modified rectangular plan, a gable roof, back porch... measures 21 by 30 feet'; 'gable roof is corrugated iron'; 'sided with six inch weatherboard'; brick chimney; two doors, kitchen entry with small covered porch
- Photo p.1: weatherboard gable-end front, large front window, door at right with small deck, boarded attic window in gable

## Match decision

point-in-footprint 72m2/10.0x7.1m vs documented 21x30ft (58m2) house: size convergence, assumptive nearest pair
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 9.2x6.4m single-story block on footprint, gable roof.
2. Openings: two windows long walls, front window+door, attic window.
3. Materials: weatherboard, corrugated-iron roof, brick chimney, entry deck.
4. Independent judge review (JUDGE.md), HELD 4.0/2.5/3.0/3.5/4.0 = 3.40.
5. Stage 5 fix: cut to five documented windows (front large + attic + 1/long wall + 1 rear), added second (kitchen) door with small covered porch and back porch with posts/shed roof; footprint none. Candidate = stage 5.

## Palette / heights

Wall [0.82, 0.79, 0.72, 1], roof [0.5, 0.5, 0.48, 1], accent [0.2, 0.2, 0.2, 1], texture clapboard. Eave 3.0m, total 4.9m.

## Gaps

- Back porch/root cellar not modeled; color from B/W photo (weathered pale siding)

## Judge reviews

Independent judge (JUDGE.md): HELD, 4.0/2.5/3.0/3.5/4.0 = 3.40; footprintProblem `none`. Fix: Cut to five documented windows, add second door, back porch and covered kitchen porch; then re-judge — closest to pass in tranche.

Stage-5 fix applied 2026-12-30 by fix agent: cut to five documented windows (front large + attic + 1/long wall + 1 rear), added second (kitchen) door with small covered porch and back porch with posts/shed roof; footprint none. Openings are proud boxes and materials carry baseColorFactor from stage 5 (proud/baseColor).

Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.8 (massing/openings/features/materials/footprint 4.0/4.0/3.5/3.5/4.0), footprintProblem `none`.
