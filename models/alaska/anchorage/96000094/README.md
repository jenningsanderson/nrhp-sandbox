---
nrhp_ref: '96000094'
name: Alaska Engineering Commission Cottage No. 25
state: alaska
county: Anchorage
city: Anchorage
address: 645 W. Third Ave.
gers_id: ee77824e-fa72-42a0-8c59-59567bae3439
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -149.89527992857143
lat: 61.22032981428571
eave_height_m: 6.1
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000094.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000094.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000094
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: d8a0a799
  rejudge_agent: 01bc377e-d08e-4625-8600-a605ccec0789
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.89527992857143
  lat: 61.22032981428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000003447fbc4a6bc62c0f1b33632349c4e40661b13bda7bc62c003f11538349c4e403faa61bfa7bc62c0da77a0a9329c4e407e0459aaa6bc62c0c83ac1a3329c4e402e14faaaa6bc62c0ec2a4943329c4e40c3352d67a5bc62c0462e933c329c4e406416eb65a5bc62c0b6b52a2e339c4e40ffdd4c96a4bc62c0cef7f829339c4e40d55e9f94a4bc62c0276bd443349c4e4043c13170a5bc62c00f290648349c4e40e4a1ef6ea5bc62c01470743a359c4e40165ffe54a6bc62c0fd2da63e359c4e40ab1ed555a6bc62c062838593349c4e4069e78fc4a6bc62c021c20996349c4e403447fbc4a6bc62c0f1b33632349c4e40
  bbox:
  - -149.895477
  - 61.2202831
  - -149.8950904
  - 61.2203749
publishable: false
---

# 96000094 - Alaska Engineering Commission Cottage No. 25

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. No render.png saved yet; tranche-level render check was by contact sheet/sample. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- 2-story rectangular AEC cottage, low gable roof, exposed rafter tails, central south entry with glazed door, evenly spaced double-hung windows
- Photos: pale/grey 2-story cottage, low gable, regular windows, entry porch

## Match decision

named Wilderness Society footprint (cottage reuse) 137m2/21.0x10.4m at 7.0m, h7.57; footprint long vs cottage, flagged too-big, documented cottage modeled inside
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: documented 2-story cottage + lower addition inside footprint.
2. Openings: evenly spaced double-hung windows, central entry.
3. Materials: grey-green siding, low gable roof, rafter tails.

## Palette / heights

Wall [0.66, 0.68, 0.64, 1], roof [0.36, 0.35, 0.34, 1], accent [0.88, 0.86, 0.8, 1], texture clapboard. Eave 6.1m, total 8.1m.

## Gaps

- Footprint too-big/long; east part shown as lower addition; reuse name noted

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 3.10 (massing/openings/features/materials/footprint 3.0/3.5/3.0/3.5/2.5), footprintProblem `too-big`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Undocumented east addition block removed (was footprint-driven, blank-walled); exposed rafter tails under both eaves; east-end windows added; central-entry facade and regular windows kept.

Unaddressed / still open: Footprint too-big/long (137 m2, 21 m) vs rectangular cottage — cottage-scale outline not rechecked this round; model now sits inside it.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-big`.
