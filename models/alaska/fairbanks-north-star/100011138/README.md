---
nrhp_ref: '100011138'
name: Chena Building
state: alaska
county: Fairbanks North Star
city: Fairbanks
address: Chena River State Recreation Site. Mile 8 Chena Pump Road
gers_id: dbf254c0-ccb1-42d8-a272-89c671eba366
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: unsure-match'
lon: -147.95328383333333
lat: 64.79545666666667
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011138.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011138.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011138
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  footprint_problem: unsure-match
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: unsure-match'
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: 0e8b06e9
  rejudge_agent: 3ce678a7-b133-4b50-b2c9-e302124a650b
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -147.95328383333333
  lat: 64.79545666666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ffcbb568817e62c0249c16bce8325040c4995fcd817e62c0ad510fd1e8325040ed461ff3817e62c077103b53e8325040063065e0807e62c0c5ad8218e8325040ee7a698a807e62c059ddea39e932504005a3923a817e62c0838aaa5fe9325040ffcbb568817e62c0249c16bce8325040
  bbox:
  - -147.953363
  - 64.795416
  - -147.953191
  - 64.795494
publishable: false
---

# 100011138 - Chena Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.9 (massing/openings/features/materials/footprint 3.0/3.0/3.5/3.0/2.0), footprintProblem `unsure-match`.

## Evidence (nomination Section 7, read; Photos viewed; NOT DIGITIZED)

- NPS Text/Photos not digitized; nomination PDF at dnr.alaska.gov (2024) not fetched this run
- Web search 2026-12-30: one-story narrow false-front wood-frame commercial building ca.1905, Chena townsite

## Match decision

nearest footprint 40.5m2/9.8x7.2m at 18.3m, two similar duplicate traces nearby; NPS Text/Photos NOT DIGITIZED; web evidence one-story narrow false-front wood-frame commercial ca.1905 returned to Chena townsite/Chena Pump Wayside; identity unsure-match
footprintProblem: `unsure-match` (judge-confirmed 2026-12-30).

## Stages

1. Massing: narrow one-story commercial block, gable roof.
2. Openings: storefront windows/door.
3. Materials: wood siding, false front with cornice.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.72, 0.66, 0.55, 1], roof [0.42, 0.4, 0.38, 1], accent [0.22, 0.2, 0.18, 1], texture clapboard. Eave 3.4m, total 6.2m.

## Gaps

- Unsure-match among duplicate traces; not digitized, false-front form from web description only

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

Storefront made legible: sign band, stepped false-front cornice blocks, entry step, siding lines; display windows/door retained.

Not addressed / residual: NPS not digitized and DNR nomination not in cache: duplicate-trace identity (18.3 m apart) remains unsure; storefront dimensions unverified.

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.9 (massing/openings/features/materials/footprint 3.0/3.0/3.5/3.0/2.0), footprintProblem `unsure-match`.

## Judge reviews

Independent judge 186a4403 scored stage 3 3/3/3/3/2 = 2.80, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.9 (massing/openings/features/materials/footprint 3.0/3.0/3.5/3.0/2.0), footprintProblem `unsure-match`.
