---
nrhp_ref: '72001542'
name: Thomas, George C., Memorial Library
state: alaska
county: Fairbanks North Star
city: Fairbanks
address: 901 1st Ave.
gers_id: 4f40451a-8a9f-40bc-bfed-57f15118fe51
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -147.7314028
lat: 64.849692475
eave_height_m: 3.4
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001542.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001542.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001542
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: 0e8b06e9
  rejudge_agent: 3ce678a7-b133-4b50-b2c9-e302124a650b
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -147.7314028
  lat: 64.849692475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000580fa9b3647762c086a28a2c63365040233aba006a7762c0325c78b963365040a37d079a6a7762c0b791578c5f365040d852f64c657762c0d537d5ff5e365040580fa9b3647762c086a28a2c63365040
  bbox:
  - -147.7317629
  - 64.8495483
  - -147.7310427
  - 64.8498367
publishable: false
---

# 72001542 - Thomas, George C., Memorial Library

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 4.0/3.5/4.0/3.5/2.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- Square log structure; hip roof over wide gallery on north and east; six log columns
- Photos: low hip roof with eyebrow dormer, wraparound gallery on log posts, large windows, chimney

## Match decision

nearest footprint 884.5m2/31.1x28.7m h~5.3 at 2.2m, too-big (lot/complex trace); documented square log library with hip roof over wide gallery north+east on six log columns modeled inside
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: square log block, hip roof, L gallery.
2. Openings: large windows, gallery door.
3. Materials: log walls/columns, shingle hip roof, eyebrow dormer.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.45, 0.36, 0.26, 1], roof [0.38, 0.34, 0.3, 1], accent [0.16, 0.13, 0.1, 1], texture log. Eave 3.4m, total 6.4m.

## Gaps

- Footprint too-big; gallery sides (N+E) mapped to +v/+u provisionally

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

Chimney reseated on hip roof slope; six log columns per gallery side (north+east, text) with rails; gallery roofs sloped instead of flat slabs.

Not addressed / residual: 884.5 m² lot/complex footprint: placement arbitrary, gallery sides provisional.

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 4.0/3.5/4.0/3.5/2.0), footprintProblem `too-big`.

## Judge reviews

Independent judge 186a4403 scored stage 3 4/3.5/4/3.5/2 = 3.40, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 4.0/3.5/4.0/3.5/2.0), footprintProblem `too-big`.
