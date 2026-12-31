---
nrhp_ref: '04000717'
name: Civil Works Residential Dwellings
state: alaska
county: Anchorage
city: Anchorage
address: 786 and 800 Delaney St.
gers_id: 5973f6e6-e656-4f1e-8494-ceae6f418a90
status: finished
held_reason: null
lon: -149.8890975
lat: 61.22760555
eave_height_m: 3.5
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000717.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000717.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000717
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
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
  lon: -149.8890975
  lat: 61.22760555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bdbdb55d72bc62c0c4c83780239d4e406621f07673bc62c035acf3b9249d4e40952c27a174bc62c0a81721e1209d4e4092ae997c73bc62c014baa69b1f9d4e40bdbdb55d72bc62c0c4c83780239d4e40
  bbox:
  - -149.889237
  - 61.2275271
  - -149.8889607
  - 61.2276833
publishable: true
---

# 04000717 - Civil Works Residential Dwellings

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. Rendered with `pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/3.5), footprintProblem `one-of-several`.

## Evidence (nomination Section 7, read; Photos viewed)

- Two mirror-image 1-story frame cottages, metal gable roofs, wide clapboard siding, interior chimneys, concrete foundations, face west over Knik Arm
- Photos: white 1-story cottages, shallow metal gable roofs, small front gable/entry projections, sparse windows

## Match decision

candidates 0 and 1 are the two mirror-image cottages at 786/800 Delaney St (128m2 at 5.4m and 145m2 at 12.4m); both modeled in one script, FOOTPRINTS and index overture list both GERS
footprintProblem: `one-of-several` (judge-confirmed 2026-12-30).

## Stages

1. Massing: two mirror 1-story cottages on their two footprints.
2. Openings: sparse windows, front doors with entry projections.
3. Materials: white wide clapboard, metal gable roofs, interior chimneys.

## Palette / heights

Wall [0.88, 0.87, 0.83, 1], roof [0.58, 0.59, 0.58, 1], accent [0.2, 0.22, 0.24, 1], texture clapboard. Eave 3.5m, total 5.7m.

## Gaps

- One-of-several in sense of two dwellings; both modeled; second cottage offset from footprint anchors, mirror plan simplified

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 3.10 (massing/openings/features/materials/footprint 3.0/3.0/2.5/3.5/3.5), footprintProblem `one-of-several`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Front cross-gable garage/entry wings added to both cottages, mirrored (garage doors, side windows), gabled entry hoods, shutters flanking exposed front windows, concrete foundation bands; both footprints kept.

Unaddressed / still open: One-of-several (two cottages, both footprints in index overture) unchanged; wing dimensions from photo form, not measured in excerpt.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/3.5), footprintProblem `one-of-several`.
