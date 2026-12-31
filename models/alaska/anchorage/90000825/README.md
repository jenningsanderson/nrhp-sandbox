---
nrhp_ref: '90000825'
name: A. E. C. Cottage No. 23
state: alaska
county: Anchorage
city: Anchorage
address: 618 Christensen Dr.
gers_id: 42eb4463-2e60-41bf-b57c-a14ec1354022
status: held
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -149.894894775
lat: 61.22001255
eave_height_m: 4.4
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000825.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000825.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000825
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: d8a0a799
  rejudge_agent: 01bc377e-d08e-4625-8600-a605ccec0789
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.894894775
  lat: 61.22001255
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dd836b49a2bc62c00dd29d712b9c4e40a04bdd3aa4bc62c0509951e2299c4e4035536baba3bc62c09923754c279c4e408ddbc3b9a1bc62c0565cc1db289c4e40dd836b49a2bc62c00dd29d712b9c4e40
  bbox:
  - -149.8950476
  - 61.2199493
  - -149.8947419
  - 61.2200758
publishable: false
---

# 90000825 - A. E. C. Cottage No. 23

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. No render.png saved yet; tranche-level render check was by contact sheet/sample. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.6 (massing/openings/features/materials/footprint 4.0/4.0/4.0/3.5/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- 1.5-story frame bungalow, gable parallel to front, open front porch, drop siding, large central front dormer (alteration), rear addition, 35ft3in front, three unsymmetrical bays, door left and paired 9/1 windows right, brick chimney near ridge
- Photos: dark siding cottage, broad front porch, shed dormer, snow roof

## Match decision

point-in candidate 132m2/13.9x9.5m, h6.06; documented cottage about 97m2, footprint too-big, documented cottage modeled inside
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 1.5-story bungalow inside footprint, front-parallel gable.
2. Openings: door left, paired windows right, central dormer.
3. Materials: dark drop siding, open porch, brick chimney.

## Palette / heights

Wall [0.42, 0.36, 0.3, 1], roof [0.36, 0.34, 0.32, 1], accent [0.88, 0.86, 0.8, 1], texture clapboard. Eave 4.4m, total 6.8m.

## Gaps

- Footprint too-big; rear addition merged into main block

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 3.30 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-big`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Rear addition separated as its own lower gabled massing distinct from the main cottage, with its own windows; 9/1 sash nine-pane upper grids on front windows; porch railing either side of the entry steps.

Unaddressed / still open: Footprint too-big (132 m2 vs documented ~97 m2) — documented plan kept.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.6 (massing/openings/features/materials/footprint 4.0/4.0/4.0/3.5/2.5), footprintProblem `too-big`.
