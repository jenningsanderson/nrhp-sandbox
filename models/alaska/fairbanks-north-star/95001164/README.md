---
nrhp_ref: '95001164'
name: F. E. Company Machine Shop
state: alaska
county: Fairbanks North Star
city: Fairbanks
address: 612 Illinois St.
gers_id: d13563b7-6ced-488c-9250-b4cbf8a8ca1e
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -147.7197515625
lat: 64.8534190375
eave_height_m: 6.1
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001164.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001164.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001164
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: 0e8b06e9
  rejudge_agent: 3ce678a7-b133-4b50-b2c9-e302124a650b
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -147.7197515625
  lat: 64.8534190375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000aa65c636047762c07e39b35da1365040fc6772d60c7762c0483dfa15a13650400b804cc60c7762c0914eb8b29f36504077a96cb30c7762c0f761180b9e36504032ace28d0c7762c093043cc49a3650404cedfb26037762c0a59d3f129b365040ae484c50037762c038f2e5aa9e3650405d555117047762c091f52fa49e365040aa65c636047762c07e39b35da1365040
  bbox:
  - -147.7203171
  - 64.8531962
  - -147.7191348
  - 64.853599
publishable: false
---

# 95001164 - F. E. Company Machine Shop

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.0/3.0/3.5/3.5/2.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- Galvanized corrugated metal over shiplap; metal/asphalt roof; north third roof ~16ft, remainder ~20ft; additions: auto shop east 48ft, electrical west 32ft, open storage north 64ft of south elevation

## Match decision

point-in-footprint 2259.1m2/57.5x46.4m h~7.8; machine shop + additions modeled inside oversized industrial footprint
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: main shop 20ft roof + north third 16ft.
2. Openings: industrial windows, big shop doors.
3. Materials: corrugated galvanized siding/roof.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.6, 0.61, 0.6, 1], roof [0.48, 0.48, 0.47, 1], accent [0.24, 0.26, 0.28, 1], texture metal. Eave 6.1m, total 7.4m.

## Gaps

- Footprint too-big; shop/addition layout simplified two roof heights

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

Roofs rebuilt clean two-height (main ~20 ft gable, north third ~16 ft shed with step wall, no overlapping planes); east auto-shop, west electrical and north open-storage additions modeled; large shop doors with panel lines on both elevations.

Not addressed / residual: 2,259.1 m² footprint oversized; addition placement provisional.

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.0/3.0/3.5/3.5/2.0), footprintProblem `too-big`.

## Judge reviews

Independent judge 186a4403 scored stage 3 2.5/3/2.5/3.5/2 = 2.70, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.0/3.0/3.5/3.5/2.0), footprintProblem `too-big`.
