---
nrhp_ref: '100006832'
name: Alaska Road Commission Shelter Cabin-Fritz’s
state: alaska
county: Yukon-Koyukuk
city: Ophir
address: North side of Hunter Trail, approx. 34 mi. from Ophir
gers_id: 90f741ac-738d-4d02-afd0-a08e198ad4b3
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -157.32789435
lat: 62.958738375
eave_height_m: 2.7
total_height_m: 4.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006832.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006832.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006832
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: 0e8b06e9
  rejudge_agent: 3ce678a7-b133-4b50-b2c9-e302124a650b
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -157.32789435
  lat: 62.958738375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002ec72b107daa63c031c2ca57b87a4f406938656e7eaa63c054083fccb97a4f4095ab69287faa63c096e99788b77a4f405a3a30ca7daa63c00863fa14b67a4f402ec72b107daa63c031c2ca57b87a4f40
  bbox:
  - -157.3280222
  - 62.9586817
  - -157.3277665
  - 62.9587951
publishable: false
---

# 100006832 - Alaska Road Commission Shelter Cabin-Fritz’s

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.9 (massing/openings/features/materials/footprint 3.0/3.0/3.0/3.5/2.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed; NOT DIGITIZED)

- NPS Text/Photos PDFs are not-digitized placeholders (fetched 2026-12-30); no Section 7 text available
- Overture named footprint is the identity evidence; ARC shelter cabins are small one-room log cabins with gable roof and front porch (type evidence, flagged)

## Match decision

named footprint Alaska Road Commission (ARC) Shelter Cabin (Fritz's Cabin) 87.4m2/10.1x9.1m at 77.1m from NRHP point, name-sim 0.90; NPS Text/Photos NOT DIGITIZED, form from ARC shelter-cabin type (log, gable, porch) modeled documented-type inside oversized footprint
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: one-room log cabin, gable roof, inside named footprint.
2. Openings: two front windows, door, side windows.
3. Materials: log walls, porch on posts, stovepipe chimney.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.45, 0.36, 0.26, 1], roof [0.38, 0.34, 0.3, 1], accent [0.16, 0.13, 0.1, 1], texture log. Eave 2.7m, total 4.1m.

## Gaps

- Text/Photos not digitized: dimensions, porch and chimney are ARC-type inference, not documented for this cabin; footprint too-big for a shelter cabin

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

Windows reduced below eave to cabin scale, sloped porch roof + rail/steps, slim stovepipe, log courses. Cabin kept at documented type size inside the oversized named footprint (placement provisional).

Not addressed / residual: Nomination Text/Photos not digitized in cache: dimensions/openings/porch remain type inference; footprint identity rests on Overture name.

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.9 (massing/openings/features/materials/footprint 3.0/3.0/3.0/3.5/2.0), footprintProblem `too-big`.

## Judge reviews

Independent judge 186a4403 scored stage 3 3/3/3/3/2 = 2.80, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.9 (massing/openings/features/materials/footprint 3.0/3.0/3.0/3.5/2.0), footprintProblem `too-big`.
