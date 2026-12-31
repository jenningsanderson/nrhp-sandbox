---
nrhp_ref: '92000444'
name: Rose Building
state: alaska
county: Fairbanks North Star
city: Fairbanks
address: 520 Church St.
gers_id: 411054d9-95fe-44fe-ae47-51b404879e46
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -147.72116846086956
lat: 64.84586324347826
eave_height_m: 7.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000444.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000444.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000444
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: 0e8b06e9
  rejudge_agent: 3ce678a7-b133-4b50-b2c9-e302124a650b
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -147.72116846086956
  lat: 64.84586324347826
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000180000002f0384c5177762c0ffc3a74a2536504044094499177762c0350bb43b24365040862c1c52167762c067bb9dd81e36504040868e1d147762c09dce5f321f3650405bed612f147762c0de4724c01f365040eadb93d1127762c0a2e7bb002036504002356bdf127762c072bf4351203650401d71c806127762c061b0766f2036504059445e20127762c08ab95add2036504062122ee4117762c0e3d3ade820365040a934bd1f127762c0f4f34b6922365040d9e66b3b127762c0c5b4caa7223650402c2ae274127762c018e137cf22365040d382bcc3127762c0539dc4d6223650400b8ad5d5137762c0595d9896223650401c0cd011147762c00cbdb49723365040462f59cb137762c0acb47ba8233650408202efe4137762c05940571124365040d046ae9b127762c0478dae77243650406479b2f6127762c0bd19355f25365040cfcaac94147762c011ea7d3e253650409c07663b157762c08e507d3125365040e312ec64157762c0b13d6997253650402f0384c5177762c0ffc3a74a25365040
  bbox:
  - -147.7216518
  - 64.8456327
  - -147.720934
  - 64.8460444
publishable: false
---

# 92000444 - Rose Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.1 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.5/2.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- Three-story log 50ft long (E/W) x 36ft wide, steep gable third story under roof, exposed rafters, shiplap gable ends; 12x36ft two-story flat-roof east addition, lean-to corrugated roof; lot 75x50ft

## Match decision

nearest footprint 1034.2m2/45.7x32.6m h~19.2 at 5.2m merged with adjacent high-rise; documented three-story log building 50x36ft + 12x36ft addition modeled inside
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: three-story log block steep gable + east addition.
2. Openings: two levels windows, dormers, door.
3. Materials: log walls, exposed rafters, metal roof.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.45, 0.36, 0.26, 1], roof [0.38, 0.34, 0.3, 1], accent [0.16, 0.13, 0.1, 1], texture log. Eave 7.2m, total 11.4m.

## Gaps

- Merged footprint: log building position provisional; gable-end shiplap not distinct material

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

Shiplap gable ends as stepped pale panels distinct from log walls; exposed rafter tails under both eaves; shiplap lean-to; log courses. Documented 50×36 ft + 12×36 ft plan anchored to street frontage.

Not addressed / residual: 1,034.2 m² footprint merged with adjacent high-rise: placement provisional.

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.1 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.5/2.0), footprintProblem `too-big`.

## Judge reviews

Independent judge 186a4403 scored stage 3 3.5/3/3/3.5/2 = 3.00, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.1 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.5/2.0), footprintProblem `too-big`.
