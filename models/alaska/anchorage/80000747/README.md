---
nrhp_ref: '80000747'
name: Pioneer School House
state: alaska
county: Anchorage
city: Anchorage
address: 3rd Ave. and Eagle St.
gers_id: 30e9fc44-fbbd-4a29-af13-524206b8fbe0
status: finished
held_reason: null
lon: -149.87557800000002
lat: 61.2199075
eave_height_m: 6.6
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000747.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000747.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000747
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  footprint_problem: unsure-match
  held_reason: null
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: d8a0a799
  rejudge_agent: 01bc377e-d08e-4625-8600-a605ccec0789
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.87557800000002
  lat: 61.2199075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f1f44a5906bc62c0105a0f5f269c4e4027dd96c805bc62c041464085239c4e4046d1031f03bc62c0164b917c259c4e4010e9b7af03bc62c0e55e6056289c4e40f1f44a5906bc62c0105a0f5f269c4e40
  bbox:
  - -149.875775
  - 61.219834
  - -149.875381
  - 61.219981
publishable: true
---

# 80000747 - Pioneer School House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. No render.png saved yet; tranche-level render check was by contact sheet/sample. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 4.0/4.0/3.5/3.5/3.0), footprintProblem `unsure-match`.

## Evidence (nomination Section 7, read; Photos viewed)

- 30ft4in x 58ft1in 2-story frame shiplap school, hip roof, 4-6 large sash windows per classroom (38x60in, patterned upper sash), corner/side/rear entrances
- Photo: white 2-story shiplap block, hip roof, tall regular windows

## Match decision

nearest candidate 194m2/18.7x10.3m at 22m, h9.46, assumptive match for documented 30ft4in x 58ft1in school; flagged unsure-match
footprintProblem: `unsure-match` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 2-story school block on footprint, hip roof.
2. Openings: large sash windows two floors, corner doors.
3. Materials: white shiplap, dark hip roof, cornice band, chimney.

## Palette / heights

Wall [0.88, 0.87, 0.83, 1], roof [0.36, 0.35, 0.34, 1], accent [0.2, 0.22, 0.24, 1], texture clapboard. Eave 6.6m, total 9.5m.

## Gaps

- Unsure-match (22m, unnamed); patterned upper sash not modeled

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 3.40 (massing/openings/features/materials/footprint 4.0/3.5/3.0/3.5/3.0), footprintProblem `unsure-match`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Patterned upper sash (fine muntin grids) on both long elevations; arctic-entry vestibules with gabled hoods and steps at both corner doors.

Unaddressed / still open: Footprint identity assumptive (unnamed nearest, 22 m, 194 m2) — unsure-match kept; size converges with documented 30x58 ft school, geometry otherwise kept.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 4.0/4.0/3.5/3.5/3.0), footprintProblem `unsure-match`.
