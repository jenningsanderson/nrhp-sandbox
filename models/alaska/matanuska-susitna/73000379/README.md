---
nrhp_ref: '73000379'
name: Knik Site
state: alaska
county: Matanuska-Susitna
city: Wasilla
address: About 15 mi. SW of Wasilla, Knik Rd.
gers_id: 8e3f4ae7-2059-40aa-b0e5-cfc0781308c7
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: one-of-several'
lon: -149.73013277142857
lat: 61.45734444285714
eave_height_m: 6.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000379.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000379.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000379
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  footprint_problem: one-of-several
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: one-of-several'
  sculptor_agent: tranche-f sculptor
  judge_agent: null
  fix_agent: ba8df94a-da35-4289-a3af-9b282f7c436c
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.73013277142857
  lat: 61.45734444285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000800000039888cfd5bb762c03caefce88aba4e40c19371e75db762c0c5bf19468bba4e40689027ee5db762c0a7c013c48aba4e40733b45585eb762c030760cd98aba4e40b821c66b5eb762c02b77555689ba4e40693a3b195cb762c0a23726d588ba4e4051e1630b5cb762c0ef7211df89ba4e4039888cfd5bb762c03caefce88aba4e40
  bbox:
  - -149.730276
  - 61.4573008
  - -149.7299793
  - 61.4573753
publishable: false
---

# 73000379 - Knik Site

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.0/3.5/2.5), footprintProblem `one-of-several`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'Only two structures remain... what is now the Knik Museum, a two-story balloon frame building that once served as a roadhouse and later a store, and a small log cabin'
- Photo p.1: two-story horizontal-siding block, steep metal gable roof, small upper windows, larger lower windows, lean-to side wing, KNIK sign in gable, stovepipe

## Match decision

point-in named Knik Museum footprint 102m2/15.4x7.5m; nomination covers museum + log cabin, museum modeled, cabin flagged one-of-several
footprintProblem: `one-of-several` (judge-confirmed 2026-12-30).

## Stages

1. Massing: two-story museum block on footprint + lean-to wing, steep gable.
2. Openings: small upper / larger lower windows, gable-end door.
3. Materials: weathered horizontal siding, metal roof, sign board, stovepipe.
4. Independent judge review (JUDGE.md), HELD 3.5/2.5/3.0/3.5/2.5 = 3.00.
5. Stage 5 fix: upper windows shrunk to small photo size (0.65w, 4.9-5.7), lower long walls 3->2/side, lean-to now shed-roofed (was gabled wing); nominated log cabin absent (museum only), one-of-several kept. Candidate = stage 5.

## Palette / heights

Wall [0.55, 0.48, 0.4, 1], roof [0.36, 0.37, 0.38, 1], accent [0.85, 0.83, 0.78, 1], texture clapboard. Eave 6.0m, total 9.0m.

## Gaps

- One-of-several: log cabin not modeled; lean-to wing from photo, undocumented in text; colors from B/W photo

## Judge reviews

Independent judge (JUDGE.md): HELD, 3.5/2.5/3.0/3.5/2.5 = 3.00; footprintProblem `one-of-several`. Fix: Shrink/ recount upper windows, shed lean-to, model or explicitly flag cabin; keep one-of-several.

Stage-5 fix applied 2026-12-30 by fix agent: upper windows shrunk to small photo size (0.65w, 4.9-5.7), lower long walls 3->2/side, lean-to now shed-roofed (was gabled wing); nominated log cabin absent (museum only), one-of-several kept. Openings are proud boxes and materials carry baseColorFactor from stage 5 (proud/baseColor).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.0/3.5/2.5), footprintProblem `one-of-several`.
