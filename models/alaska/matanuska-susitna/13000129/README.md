---
nrhp_ref: '13000129'
name: Campbell House
state: alaska
county: Matanuska-Susitna
city: Palmer
address: 1540 Inner Springer Loop
gers_id: bbd9fd15-6603-4496-b658-40da2d8fb141
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: unsure-match'
lon: -149.127121275
lat: 61.57094975
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000129.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000129.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000129
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  footprint_problem: unsure-match
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: unsure-match'
  sculptor_agent: tranche-f sculptor
  judge_agent: null
  fix_agent: ba8df94a-da35-4289-a3af-9b282f7c436c
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.127121275
  lat: 61.57094975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002dd4f59f10a462c07d19315816c94e4032d3ac2212a462c0bfdaac5516c94e40d3b36a2112a462c04fcf166b13c94e40e9047e9e10a462c00e0e9b6d13c94e402dd4f59f10a462c07d19315816c94e40
  bbox:
  - -149.1272138
  - 61.5709051
  - -149.1270287
  - 61.5709944
publishable: false
---

# 13000129 - Campbell House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.1 (massing/openings/features/materials/footprint 3.5/3.5/3.0/3.0/2.5), footprintProblem `unsure-match`.

## Evidence (nomination Section 7, read; Photos viewed; NOT DIGITIZED)

- '1.5-story side gable farmhouse... chimney centrally positioned at the apex of the moderately pitched roof... composite rolled roofing... exposed rafter tails across the front elevation'
- 'eastern portion of front: wood 6/6 double hung window and Colony vertical plank door near center; western half: paired wood 6/6 double hung windows'; log chicken coop behind (not modeled)
- Photos PDF not digitized (placeholder); form from Section 7 text only

## Match decision

exact-name Campbell House footprint 97m2/9.9x9.9m at 209m (rural tract, NRHP point offset); no other named candidate; flagged unsure-match
footprintProblem: `unsure-match` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 1.5-story side-gable farmhouse on named footprint.
2. Openings: front door + paired/single 6/6 windows, upper windows.
3. Materials: pale siding, rolled roofing, central chimney, rafter tails.
4. Independent judge review (JUDGE.md), HELD 3.0/2.5/2.5/3.0/2.5 = 2.70.
5. Stage 5 fix: removed invented dormers, asymmetric front (two 6/6 west of door, one east; door/window overlap removed), exposed rafter tails, Colony plank door; text-only, unsure-match kept. Candidate = stage 5.

## Palette / heights

Wall [0.8, 0.76, 0.68, 1], roof [0.38, 0.36, 0.34, 1], accent [0.2, 0.18, 0.16, 1], texture clapboard. Eave 3.6m, total 6.0m.

## Gaps

- Photos not digitized: colors/bay rhythm from text; 209m name match flagged unsure; chicken coop (2nd contributing building) not modeled

## Judge reviews

Independent judge (JUDGE.md): HELD, 3.0/2.5/2.5/3.0/2.5 = 2.70; footprintProblem `unsure-match`. Fix: Remove dormers, asymmetric 2+door+1 front, add rafter tails; label text-only in all counts; verify 209 m match/anchor.

Stage-5 fix applied 2026-12-30 by fix agent: removed invented dormers, asymmetric front (two 6/6 west of door, one east; door/window overlap removed), exposed rafter tails, Colony plank door; text-only, unsure-match kept. Openings are proud boxes and materials carry baseColorFactor from stage 5 (proud/baseColor).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.1 (massing/openings/features/materials/footprint 3.5/3.5/3.0/3.0/2.5), footprintProblem `unsure-match`.
