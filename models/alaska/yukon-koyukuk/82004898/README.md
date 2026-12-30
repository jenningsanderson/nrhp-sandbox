---
nrhp_ref: '82004898'
name: Ruby Roadhouse
state: alaska
county: Yukon-Koyukuk
city: Ruby
address: Olson St.
gers_id: f75fbc0b-2c5a-4b52-8df3-bb3aad13ddb9
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: one-of-several'
lon: -155.493093675
lat: 64.739692575
eave_height_m: 3.1
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004898.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004898.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004898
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
  footprint_problem: one-of-several
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: one-of-several'
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: 0e8b06e9
  rejudge_agent: 3ce678a7-b133-4b50-b2c9-e302124a650b
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.493093675
  lat: 64.739692575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000eb6289bdc66f63c003d2fe07582f5040f0eb76acc86f63c0df71e547572f50405b74571bc86f63c0ec394437562f5040713b342cc66f63c0453af2f6562f5040eb6289bdc66f63c003d2fe07582f5040
  bbox:
  - -155.4932463
  - 64.7396372
  - -155.492941
  - 64.739748
publishable: false
---

# 82004898 - Ruby Roadhouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.1 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.5/2.0), footprintProblem `one-of-several`.

## Evidence (nomination Section 7, read; Photos viewed)

- Low sprawling frame complex; red-brick asphalt sheeting over original board-and-batten; sheet-metal roof; three fire-brick chimneys; nine 2x3ft multi-pane windows
- 1935 building ~30x30ft with 20x20ft kitchen wing; later 30x60ft guest addition

## Match decision

nearest footprint 98.3m2/12.4x8.0m at 6.7m chosen; roadhouse is a complex (Doc Frost log cabin 16x18.5ft, Tackstrom house, 1935 ~30x30ft building + 20x20ft kitchen wing + later 30x60ft guest addition) of which this is one part: one-of-several/too-small for whole complex
footprintProblem: `one-of-several` (judge-confirmed 2026-12-30).

## Stages

1. Massing: main block + kitchen wing, gable roofs.
2. Openings: multi-pane windows, front door.
3. Materials: red-brick asphalt sheeting, sheet-metal roof, three chimneys.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.55, 0.32, 0.26, 1], roof [0.5, 0.5, 0.48, 1], accent [0.3, 0.18, 0.15, 1], texture shingle. Eave 3.1m, total 6.0m.

## Gaps

- Only one footprint of the complex modeled (main block + wing); guest addition and log cabin parts not in this footprint

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

Nine documented 2×3 ft multi-pane windows (5+4) replace four oversized openings; chimneys slimmed; log-cabin and guest-addition volumes annexed with provisional placement.

Not addressed / residual: Complex extends beyond the single matched footprint; annex placement is provisional, not surveyed, and footprint fit cannot rise without rematch.

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.1 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.5/2.0), footprintProblem `one-of-several`.

## Judge reviews

Independent judge 186a4403 scored stage 3 3/3/3.5/3.5/2 = 3.00, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.1 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.5/2.0), footprintProblem `one-of-several`.
