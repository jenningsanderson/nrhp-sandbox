---
nrhp_ref: '100006828'
name: Gould Cabin
state: alaska
county: Fairbanks North Star
city: Fairbanks
address: 105 Dunkel St.
gers_id: 592f2dcf-2841-4e5b-ae09-fca1562a510b
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -147.71323765
lat: 64.84585445
eave_height_m: 2.6
total_height_m: 3.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006828.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006828.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006828
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: 0e8b06e9
  rejudge_agent: 3ce678a7-b133-4b50-b2c9-e302124a650b
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -147.71323765
  lat: 64.84585445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000023bbd232d27662c04dc6e704233650401161b2a7d37662c0a17f27d2223650408586b47cd37662c0485167ee2136504098e0d407d27662c0dd5559252236504023bbd232d27662c04dc6e70423365040
  bbox:
  - -147.7133368
  - 64.845821
  - -147.7131385
  - 64.8458874
publishable: false
---

# 100006828 - Gould Cabin

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.0/3.0/3.5/3.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed; NOT DIGITIZED)

- NPS Text/Photos not digitized (placeholder PDFs, fetched 2026-12-30)
- Web/HABS via search 2026-12-30: 16.5x20.5ft round spruce log, saddle-notched, low metal gable roof extending 5.5ft over front porch, two rooms, rear addition removed (sketchesofalaska.com Gould/Dunkel St cabin; morristhompsoncenter.org exhibits)

## Match decision

point-in-footprint 51.9m2/8.6x6.1m; NPS Text/Photos NOT DIGITIZED; web/HABS evidence: 16.5x20.5ft round spruce log cabin, low metal gable extending 5.5ft over front porch, rear addition removed
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 16.5x20.5ft log cabin, low gable.
2. Openings: windows, porch door.
3. Materials: round spruce log, metal roof over porch.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.48, 0.38, 0.27, 1], roof [0.45, 0.47, 0.46, 1], accent [0.18, 0.15, 0.12, 1], texture log. Eave 2.6m, total 3.9m.

## Gaps

- Not digitized: evidence web/HABS only; footprint larger than cabin+porch

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

Porch roof rebuilt as sloped metal shed roof (no pale slab/roof strips), log courses, porch rail and steps.

Not addressed / residual: NPS Text/Photos not digitized: openings/porch unverifiable against nomination; footprint larger than cabin+porch.

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.0/3.0/3.5/3.0), footprintProblem `too-big`.

## Judge reviews

Independent judge 186a4403 scored stage 3 3.5/3/3/3.5/3 = 3.20, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.0/3.0/3.5/3.0), footprintProblem `too-big`.
