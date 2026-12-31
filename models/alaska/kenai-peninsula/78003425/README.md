---
nrhp_ref: '78003425'
name: Cooper Landing Post Office
state: alaska
county: Kenai Peninsula
city: Cooper Landing
address: Sterling Hwy.
gers_id: 8eea588b-59fe-4e68-ae1e-8c232bce1a1b
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -149.811598025
lat: 60.489562425
eave_height_m: 4.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003425.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003425.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003425
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: d8a0a799
  rejudge_agent: 01bc377e-d08e-4625-8600-a605ccec0789
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.811598025
  lat: 60.489562425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000067237c94f6b962c00f098442a93e4e4086f99749f9b962c0ef810cd3ad3e4e4089bc40a4fab962c0de509db3aa3e4e404f965aeff7b962c09397eb23a63e4e4067237c94f6b962c00f098442a93e4e40
  bbox:
  - -149.8118459
  - 60.4894452
  - -149.8113501
  - 60.4896797
publishable: false
---

# 78003425 - Cooper Landing Post Office

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. Rendered with `pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.0/3.5/4.0/2.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- Chalet-type log post office, overhanging front porch entrance with antlers/memorabilia, enlarged rear extension following same roof lines, concrete/brick steps
- Photos: very steep dark gable roof nearly to ground at front, log walls, triangular gable truss, lower side/rear wing

## Match decision

exact-name Cooper Landing Post Office pool footprint 330m2/23.9x14.0m, 1271m from NRHP point; footprint too-big vs documented chalet cabin, documented form modeled inside it
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: steep chalet log block + rear extension inside named footprint.
2. Openings: front door/windows under overhang porch.
3. Materials: logs, dark steep roof, porch posts, antler motif, steps.

## Palette / heights

Wall [0.48, 0.38, 0.28, 1], roof [0.28, 0.27, 0.26, 1], accent [0.85, 0.82, 0.75, 1], texture log. Eave 4.0m, total 8.6m.

## Gaps

- Footprint too-big (330m2); antlers/memorabilia simplified to crossed bars; chalet position inside polygon approximate

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 3.00 (massing/openings/features/materials/footprint 3.5/3.0/3.0/3.5/2.0), footprintProblem `too-big`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Side wing given its pale metal roof (photo), triangular gable truss with tie beam/king post/stepped diagonals and sign board on both chalet gable ends, antler ornament (crossed beams with tines) under the porch overhang, protruding log corner ends.

Unaddressed / still open: Footprint too-big (330 m2 vs documented chalet) — documented size kept inside it; no cabin-scale outline rechecked in latest Overture this round.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.0/3.5/4.0/2.0), footprintProblem `too-big`.
