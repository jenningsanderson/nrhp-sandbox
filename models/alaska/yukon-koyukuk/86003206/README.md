---
nrhp_ref: '86003206'
name: Sanctuary River Cabin No. 31
state: alaska
county: Yukon-Koyukuk
city: Denali National Park & Preserve
address: On Sanctuary River at Mile 22.7 S of Park Rd.
gers_id: 2deca14f-0a51-4199-b601-5becf8a65d07
status: finished
held_reason: null
lon: -149.47329812499999
lat: 63.722827575
eave_height_m: 2.6
total_height_m: 4.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003206.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003206.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003206
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 4.5
  footprint_fit: 4.5
  footprint_problem: none
  held_reason: null
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.47329812499999
  lat: 63.722827575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d5b727a325af62c050fd834886dc4f4073a1f2af25af62c08c1b6d0b85dc4f40f3188ae024af62c05d69beef84dc4f40cf9ecbd424af62c00909073186dc4f40d5b727a325af62c050fd834886dc4f40
  bbox:
  - -149.4733505
  - 63.7228069
  - -149.473246
  - 63.722848
publishable: true
---

# 86003206 - Sanctuary River Cabin No. 31

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.9 (massing/openings/features/materials/footprint 4.0/3.5/3.5/4.0/4.5), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- Log cabin 14x16ft interior, 1 story, medium gable roof wood shakes, gable extends to porch on peeled logs, multi-light windows, shutters

## Match decision

named Sanctuary River Cabin No. 31, 20.8m2/4.9x4.2m at 94.7m (name-sim 1.00); documented 14x16ft log cabin fits
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 14x16ft log cabin, medium gable shake roof.
2. Openings: multi-light windows, porch door.
3. Materials: log walls, shake roof, peeled-log porch posts.

## Palette / heights

Wall [0.45, 0.36, 0.26, 1], roof [0.38, 0.34, 0.3, 1], accent [0.16, 0.13, 0.1, 1], texture log. Eave 2.6m, total 4.0m.

## Gaps

- Porch side provisional; shutters not modeled

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.9 (massing/openings/features/materials/footprint 4.0/3.5/3.5/4.0/4.5), footprintProblem `none`.
