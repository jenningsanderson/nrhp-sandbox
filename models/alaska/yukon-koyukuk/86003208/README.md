---
nrhp_ref: '86003208'
name: Igloo Creek Cabin No. 25
state: alaska
county: Yukon-Koyukuk
city: Denali National Park & Preserve
address: Near Igloo Creek at Mile 34.1 N of Park Rd.
gers_id: 090e5714-7578-4202-97fc-bd4af91407bc
status: finished
held_reason: null
lon: -149.585513825
lat: 63.609469125000004
eave_height_m: 2.6
total_height_m: 4.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003208.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003208.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003208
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
  lon: -149.585513825
  lat: 63.609469125000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dbb1c7fabcb262c08733bf9a03ce4f4052cebcc1bcb262c09aa4e83702ce4f40f9e41714bcb262c03af8d39002ce4f406778584dbcb262c093c7d3f203ce4f40dbb1c7fabcb262c08733bf9a03ce4f40
  bbox:
  - -149.5855688
  - 63.6094427
  - -149.5854588
  - 63.6094955
publishable: true
---

# 86003208 - Igloo Creek Cabin No. 25

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.9 (massing/openings/features/materials/footprint 4.0/3.5/3.5/4.0/4.5), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- Log cabin 14x16ft, medium gable roof shakes, porch

## Match decision

named Igloo Patrol Cabin candidate 1 (20.9m2/4.9x4.3m at 54.6m) chosen over nearer unnamed similar footprint at 21.3m by name convergence; documented 14x16ft log cabin fits
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 14x16ft log cabin, gable shake roof.
2. Openings: windows, porch door.
3. Materials: log walls, shake roof, porch posts.

## Palette / heights

Wall [0.45, 0.36, 0.26, 1], roof [0.38, 0.34, 0.3, 1], accent [0.16, 0.13, 0.1, 1], texture log. Eave 2.6m, total 4.1m.

## Gaps

- Nearer unnamed footprint rejected on name evidence; porch side provisional

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.9 (massing/openings/features/materials/footprint 4.0/3.5/3.5/4.0/4.5), footprintProblem `none`.
