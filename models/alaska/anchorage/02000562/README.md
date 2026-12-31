---
nrhp_ref: '02000562'
name: Mt. Alyeska Roundhouse
state: alaska
county: Anchorage
city: Girdwood
address: Approx. 2 mil W of Alyeska
gers_id: d7e8113f-99f3-4ee9-9967-a67339fb2650
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: none'
lon: -149.0804389125
lat: 60.9615102875
eave_height_m: 4.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000562.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000562.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000562
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.5
  - 2.5
  - 3.5
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: none'
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: d8a0a799
  rejudge_agent: 01bc377e-d08e-4625-8600-a605ccec0789
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.0804389125
  lat: 60.9615102875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e51e5c4b92a262c09605137f147b4e40cdf0fa2793a262c00dda50d6147b4e401ab9b8d793a262c08b43ec02147b4e40fc9f0d0a94a262c068cf656a127b4e400837be9b93a262c09eba4d13117b4e4032a2fec492a262c033f0eda7107b4e409dfccc0f92a262c0f142df82117b4e40ca445bdf91a262c0a3714d26137b4e40e51e5c4b92a262c09605137f147b4e40
  bbox:
  - -149.0805712
  - 60.9614458
  - -149.0803067
  - 60.9615734
publishable: false
---

# 02000562 - Mt. Alyeska Roundhouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. Rendered with `pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.9 (massing/openings/features/materials/footprint 3.5/2.5/2.5/2.5/3.5), footprintProblem `none`.

## Evidence (nomination not digitized; substitute evidence below)

- NPS Text and Photos PDFs not digitized (22KB placeholders); Mapillary panorama search at site returned no coverage (2026-12-30)
- Form from octagonal footprint and name: octagonal mountain lodge/roundhouse with conical/hip roof and ring of windows

## Match decision

point-in named Roundhouse footprint 149m2/14.4x14.2m octagon; identity certain by name and point
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: octagonal lodge block on footprint, conical roof.
2. Openings: ring of windows, front door.
3. Materials: wood siding assumed, dark conical roof, chimney.

## Palette / heights

Wall [0.55, 0.46, 0.36, 1], roof [0.34, 0.33, 0.32, 1], accent [0.85, 0.82, 0.74, 1], texture clapboard. Eave 4.6m, total 8.6m.

## Gaps

- Evidence gap: nomination not digitized, no Mapillary coverage; colors, window rhythm and roof profile assumed from octagonal lodge typology; square stage-1 block overlaid by octagonal prism

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 2.80 (massing/openings/features/materials/footprint 3.0/2.5/2.5/2.5/3.5), footprintProblem `none`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Evidence-capped: square stage block removed so the plan is a clean octagon (the one verified fact, named footprint); ring of plain windows seated on the octagon faces, eave ring closing wall to cone.

Unaddressed / still open: Not digitized, no Mapillary: wall colour, roof profile, storeys and features remain labelled typology, not verified appearance. Needs nomination/photos or current imagery.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.9 (massing/openings/features/materials/footprint 3.5/2.5/2.5/2.5/3.5), footprintProblem `none`.
