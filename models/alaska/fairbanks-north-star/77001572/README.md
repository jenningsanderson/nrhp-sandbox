---
nrhp_ref: '77001572'
name: Hinckley-Creamer Dairy
state: alaska
county: Fairbanks North Star
city: Fairbanks
address: Between Farmer's Loop and College Rd.
gers_id: b79154e5-bee5-45e7-b031-329eb9ab570f
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: one-of-several'
lon: -147.73945805
lat: 64.8642662875
eave_height_m: 4.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001572.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001572.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001572
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  footprint_problem: one-of-several
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: one-of-several'
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: 0e8b06e9
  rejudge_agent: 3ce678a7-b133-4b50-b2c9-e302124a650b
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -147.73945805
  lat: 64.8642662875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a7d2aaf1ad7762c03b5c61b05137504051398144ae7762c0b3f1bb4450375040f42e83d6a87762c09c56653a4f375040eefb81bca87762c0787de6ac4f3750405734e72aa77762c08a5ea16a4f3750403fc4060ba77762c0a258b8f64f375040d68ba19ca87762c0c5179238503750404bc8ac83a87762c024c10aa650375040a7d2aaf1ad7762c03b5c61b051375040
  bbox:
  - -147.7400229
  - 64.8642107
  - -147.739141
  - 64.8643609
publishable: false
---

# 77001572 - Hinckley-Creamer Dairy

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.0/2.5), footprintProblem `one-of-several`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'modern dairy barn of Gothic proportions, measuring 36 by 110 feet'; large gambrel-roofed barn; surviving two-story frame house, bunkhouse/business office with garage, boiler house remains
- Photo: aerial of dairy complex in fields

## Match decision

candidate 1 elongated barn footprint 351.8m2/41.5x9.9m at 18.2m chosen over candidate 0 Creamer's Dairy complex polygon 1682.8m2; CB5 complex (barn, house, bunkhouse/office/garage, boiler house) of which gambrel barn modeled: one-of-several
footprintProblem: `one-of-several` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 36x110ft gambrel barn.
2. Openings: side windows, big sliding door, loft window.
3. Materials: light siding, gambrel roof, cupola vent.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.72, 0.68, 0.6, 1], roof [0.45, 0.44, 0.42, 1], accent [0.3, 0.28, 0.25, 1], texture clapboard. Eave 4.6m, total 9.2m.

## Gaps

- Only barn modeled; house/bunkhouse/boiler house in complex polygon not modeled; barn colors from type (aerial B/W)

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

Gambrel rebuilt as clean panelized two-slope roof with gambrel end walls over 36×110 ft plan; cupola seated on ridge; house and bunkhouse/office/garage volumes annexed (provisional placement).

Not addressed / residual: Annex placement provisional; barn plan proportions vs footprint still differ.

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.0/2.5), footprintProblem `one-of-several`.

## Judge reviews

Independent judge 186a4403 scored stage 3 3/3.5/3/3/2.5 = 3.00, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.0/2.5), footprintProblem `one-of-several`.
