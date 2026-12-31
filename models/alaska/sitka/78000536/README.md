---
nrhp_ref: '78000536'
name: Mills House
state: alaska
county: Sitka
city: Sitka
address: 315 Seward St.
gers_id: 8dc59c66-0e5c-4498-8651-028dbb41b647
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-small'
lon: -135.3381455
lat: 57.05101953333334
eave_height_m: 7.2
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000536.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000536.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000536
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
  footprint_problem: too-small
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-small'
  sculptor_agent: tranche-e sculptor
  judge_agent: d583e4d2-cdba-44df-9f89-068dd7e77bb1
  fix_agent: dfb60357-7d28-4e7a-a4c4-618092454f28
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -135.3381455
  lat: 57.05101953333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000021e62cdd2ea60c061aaf46e87864c4017df066bd2ea60c074ed0be885864c40d415c7dcd0ea60c05b012ac187864c40ee06d15ad1ea60c00787cdb689864c40f6b75f99d2ea60c0d2037a3c88864c40c705b17dd2ea60c0143bbfcd87864c40021e62cdd2ea60c061aaf46e87864c40
  bbox:
  - -135.3382327
  - 57.0509615
  - -135.3379959
  - 57.0510777
publishable: false
---

# 78000536 - Mills House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.0/2.5), footprintProblem `too-small`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'full basement... two living floors, surmounted by a medium gabled roof with twin dormers front and back'
- 'one-story glass enclosed sun porch' across front; Palladian windows in attic dormers/gable ends; 8-over-1 double-hung windows, four per side wall per floor
- Photo: tall gabled house, glazed sun porch with columns above, dormer with Palladian window

## Match decision

nearest pair: 95m2 at 5.4m chosen over 35m2 fragment at 1.8m; size fits two-living-floor house
footprintProblem: `too-small` (judge-confirmed 2026-12-30).

## Stages

1. Massing: two-story gabled cube + front sun-porch block.
2. Openings: four windows/side/floor, glazed porch, central entry.
3. Materials: mid-tone siding, white trim/columns, twin Palladian dormers.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.62, 0.58, 0.52, 1], roof [0.36, 0.34, 0.33, 1], accent [0.88, 0.87, 0.83, 1], texture siding. Eave 6.6m, total 9.4m.

## Gaps

- Footprint irregular; sun-porch glazing simplified to large panes; identity assumptive between two similar footprints

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent d583e4d2-cdba-44df-9f89-068dd7e77bb1): massing/openings/features/materials/footprint 3.5 / 3.0 / 3.5 / 3.0 / 2.0, mean 3.00, HELD, footprintProblem `too-small`.

Stage 5 fix 2026-12-30 (fix agent dfb60357-7d28-4e7a-a4c4-618092454f28, did not judge): modelled at documented 42.5x35 ft centred on too-small outline with half-basement and basement transom windows, glazed sun porch with pillars carried to roof, twin Palladian dormers front/back (arched centre lights), four windows per side per floor, dark glazing (was pale accent); proud openings, panelized walls, wall baseColorFactor; too-small kept.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.0/2.5), footprintProblem `too-small`.
