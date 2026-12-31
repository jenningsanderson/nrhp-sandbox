---
nrhp_ref: '79003762'
name: St. Peter's Episcopal Church
state: alaska
county: Kenai Peninsula
city: Seward
address: 2nd Ave. and Adams St.
gers_id: acbbedd6-dd33-422b-a618-59f9ecba41e9
status: finished
held_reason: null
lon: -149.4442672625
lat: 60.10268685
eave_height_m: 5.6
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003762.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003762.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003762
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  footprint_problem: one-of-several
  held_reason: null
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: d8a0a799
  rejudge_agent: 01bc377e-d08e-4625-8600-a605ccec0789
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.4442672625
  lat: 60.10268685
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d1a2885638ae62c0f32cf7b8250d4e4025a1e35938ae62c065784721240d4e401924d81338ae62c0a639c31e240d4e40d7625c1638ae62c01e1439e9220d4e401db1715835ae62c0d61fbcd1220d4e4032e5435035ae62c0ab7af99d260d4e4066ef31fd37ae62c0f26e76b5260d4e405ace4aff37ae62c034ee72b6250d4e40d1a2885638ae62c0f32cf7b8250d4e40
  bbox:
  - -149.4443788
  - 60.1026251
  - -149.444008
  - 60.1027438
publishable: true
---

# 79003762 - St. Peter's Episcopal Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. Rendered with `pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 3.5/4.0/4.0/3.5/3.0), footprintProblem `one-of-several`.

## Evidence (nomination Section 7, read; Photos viewed)

- Church 33x70ft with undercroft/basement with many windows, main chamber 1916, steeple relocated rearward after 1953
- Pointed-arch leaded windows three per side, vestibule double door
- Photos: dark shingled steep-gable church, pointed-arch windows, small rear steeple with cross, round gable window

## Match decision

exact-name St. Peter Episcopal Church pool footprint 247m2/20.5x13.0m, 201m from NRHP point; nomination includes church + rectory, church modeled, flagged one-of-several
footprintProblem: `one-of-several` (judge-confirmed 2026-12-30).

## Stages

1. Massing: long steep-gable church on named footprint.
2. Openings: three pointed-arch windows per side, vestibule door, undercroft windows.
3. Materials: dark shingles, rear steeple with cross.

## Palette / heights

Wall [0.42, 0.36, 0.3, 1], roof [0.26, 0.25, 0.24, 1], accent [0.85, 0.82, 0.74, 1], texture shingle. Eave 5.6m, total 12.8m.

## Gaps

- One-of-several: rectory not modeled; undercroft windows simplified; steeple position per nomination/photo

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 3.40 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/3.0), footprintProblem `one-of-several`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

True round gable window (disc, was pointed/gothic), regular undercroft window rows on both long sides and east end with water-table band.

Unaddressed / still open: Rectory not modelled (no dimensions in cached excerpt) — one-of-several kept explicit here and in index; church only.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 3.5/4.0/4.0/3.5/3.0), footprintProblem `one-of-several`.
