---
nrhp_ref: '01000022'
name: Gill, Oscar, House
state: alaska
county: Anchorage
city: Anchorage
address: 1344 W. 10th Ave.
gers_id: 30ff4c4a-8b28-4db9-a11b-f8c5d1b3f022
status: finished
held_reason: null
lon: -149.90892116666666
lat: 61.212490333333335
eave_height_m: 5.9
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000022.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000022.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000022
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: null
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.90892116666666
  lat: 61.212490333333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a20c553115bd62c026512ff8349b4e40fa0967b716bd62c026512ff8349b4e40eee87fb916bd62c01c3f541a319b4e409087bebb15bd62c01c3f541a319b4e409087bebb15bd62c0bc02d193329b4e40a20c553115bd62c0bc02d193329b4e40a20c553115bd62c026512ff8349b4e40
  bbox:
  - -149.909024
  - 61.212436
  - -149.908837
  - 61.212554
publishable: true
---

# 01000022 - Gill, Oscar, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. Rendered with `pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo textures. Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.8 (massing/openings/features/materials/footprint 4.0/3.5/3.5/4.0/4.0), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- 34x24ft 2-story house with 34x10ft shed addition at rear, arctic entry at front, shiplap siding, E-W gable corrugated metal roof, exposed rafter tails and gable brackets, 1/1 windows, faces north
- Photos: white 2-story house, shallow metal gable roof, central gabled entry porch, symmetric windows, rear lean-to porch

## Match decision

candidate 1 (114m2/14.8x11.4m, h5.73) at 6.1m chosen over 404m2 merged candidate 0; documented 34x24ft house + 34x10ft rear shed addition converges
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 2-story main block + rear shed addition on footprint.
2. Openings: symmetric 1/1 windows, central arctic entry.
3. Materials: white shiplap, corrugated metal gable roof, brackets, chimney.

## Palette / heights

Wall [0.89, 0.88, 0.84, 1], roof [0.55, 0.56, 0.55, 1], accent [0.2, 0.22, 0.24, 1], texture clapboard. Eave 5.9m, total 8.0m.

## Gaps

- Arctic entry simplified as gabled porch block; rafter tails as brackets

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.8 (massing/openings/features/materials/footprint 4.0/3.5/3.5/4.0/4.0), footprintProblem `none`.
