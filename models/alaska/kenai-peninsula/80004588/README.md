---
nrhp_ref: '80004588'
name: St. Nicholas Chapel
state: alaska
county: Kenai Peninsula
city: Seldovia
address: In Seldovia
gers_id: 22d507e9-f3a1-4b86-b13b-40d0258e7f02
status: held
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -151.7164325
lat: 59.4394054
eave_height_m: 4.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004588.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004588.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004588
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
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
  lon: -151.7164325
  lat: 59.4394054
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006a5611c9ebf662c05d2beb483fb84d40b62fa017eef662c0681b24e93fb84d403ffca13eeef662c0348463963db84d40f22213f0ebf662c028942af63cb84d406a5611c9ebf662c05d2beb483fb84d40
  bbox:
  - -151.7165826
  - 59.4393604
  - -151.7162824
  - 59.4394504
publishable: false
---

# 80004588 - St. Nicholas Chapel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. Rendered with `pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.6 (massing/openings/features/materials/footprint 4.0/3.5/4.0/4.0/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- Main chamber 37ft10.5in x 21ft2in, medium low gable roof, quadrangular cupola with pyramidal roof and Orthodox cross
- West tower 8ft2in x 8ft6.5in, octagonal bell tower with pyramidal roof and high cross
- Photo: white chapel, two pyramidal-roofed towers/cupolas with crosses, dark gable roof

## Match decision

exact-name St. Nicholas Chapel pool footprint 127m2/16.1x7.9m, 1093m from NRHP point; documented main + tower about 91m2, footprint too-big, documented chapel modeled inside
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: documented nave + west bell tower inside named footprint.
2. Openings: three windows long walls, tower door.
3. Materials: white siding, dark roof, cupola + bell tower with Orthodox crosses.

## Palette / heights

Wall [0.89, 0.88, 0.84, 1], roof [0.33, 0.34, 0.35, 1], accent [0.2, 0.22, 0.24, 1], texture clapboard. Eave 4.2m, total 11.0m.

## Gaps

- Footprint too-big (127 vs ~91m2 documented); onion/pyramidal profiles approximated with cones

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 3.30 (massing/openings/features/materials/footprint 3.5/3.0/3.5/4.0/2.5), footprintProblem `too-big`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

West tower rebuilt quadrangular: square bell stage with arched bell openings on all four faces, pyramidal cap and cross (was octagonal cone); tower side windows added; eastern octagonal cupola kept.

Unaddressed / still open: Footprint too-big (127 m2 vs documented ~91 m2, 1093 m from NRHP point) — documented dimensions kept; no ~91 m2 outline rechecked this round.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.6 (massing/openings/features/materials/footprint 4.0/3.5/4.0/4.0/2.5), footprintProblem `too-big`.
