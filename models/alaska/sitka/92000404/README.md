---
nrhp_ref: '92000404'
name: Hanlon--Osbakken House
state: alaska
county: Sitka
city: Sitka
address: 419 Lincoln St.
gers_id: 93870937-3758-4f09-99a5-bdb05044613e
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: unsure-match'
lon: -135.330858675
lat: 57.0514867
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000404.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000404.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000404
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  footprint_problem: unsure-match
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: unsure-match'
  sculptor_agent: tranche-e sculptor
  judge_agent: d583e4d2-cdba-44df-9f89-068dd7e77bb1
  fix_agent: dfb60357-7d28-4e7a-a4c4-618092454f28
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -135.330858675
  lat: 57.0514867
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bfc0070a97ea60c0b2c7fabc98864c402769fe9896ea60c0d262df0495864c407845f0bf95ea60c01fe6817e95864c402aedc33096ea60c0ff4a9d3699864c40bfc0070a97ea60c0b2c7fabc98864c40
  bbox:
  - -135.3309374
  - 57.0514227
  - -135.33078
  - 57.0515507
publishable: false
---

# 92000404 - Hanlon--Osbakken House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.9 (massing/openings/features/materials/footprint 3.0/3.0/3.0/3.0/2.5), footprintProblem `unsure-match`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'two-story gabled house... L plan... gabled roof extends over a porch'; 'right, a two story canted bay... square butt shingles side the canted bay'
- 'shiplap siding with vertical corner boards'; central door with transom, porch single post, scrolled brackets
- Photo: small gabled house, canted bay right, porch, dormer bay above, picket fence

## Match decision

85m2 house at 8.5m chosen; point-in-footprint 565m2 Pacific High School is neighboring merged block, explicitly rejected
footprintProblem: `unsure-match` (judge-confirmed 2026-12-30).

## Stages

1. Massing: two-story gabled house block.
2. Openings: canted two-story bay, porch with post, central transomed door.
3. Materials: shiplap siding, shingled bay, dormer, chimney.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.78, 0.74, 0.66, 1], roof [0.38, 0.35, 0.32, 1], accent [0.88, 0.87, 0.83, 1], texture siding. Eave 5.6m, total 8.6m.

## Gaps

- Identity assumptive (unnamed footprint, size/position convergence); L addition simplified

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent d583e4d2-cdba-44df-9f89-068dd7e77bb1): massing/openings/features/materials/footprint 3.0 / 3.0 / 2.5 / 3.0 / 2.5, mean 2.80, HELD, footprintProblem `unsure-match`.

Stage 5 fix 2026-12-30 (fix agent dfb60357-7d28-4e7a-a4c4-618092454f28, did not judge): canted two-storey bay made to project 1.5 m in shingled material with a window in each canted plane on both floors, porch with posts/scrolled brackets/balustrade/transom door, L-plan rear addition modelled, dark glazing (was pale accent); proud openings, panelized walls, wall baseColorFactor; unsure-match kept until identity verified.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.9 (massing/openings/features/materials/footprint 3.0/3.0/3.0/3.0/2.5), footprintProblem `unsure-match`.
