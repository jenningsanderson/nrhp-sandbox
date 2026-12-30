---
nrhp_ref: '87000716'
name: First Lutheran Church
state: alaska
county: Ketchikan Gateway
city: Ketchikan
address: 1200 Tongass Ave.
gers_id: f4e41ff9-a4b1-476a-b1d2-b3029c88b9a4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: wrong-shape'
lon: -131.65719753000002
lat: 55.34528047
eave_height_m: 7.0
total_height_m: 18.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000716.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000716.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000716
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  footprint_problem: wrong-shape
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: wrong-shape'
  sculptor_agent: tranche-d sculptor
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -131.65719753000002
  lat: 55.34528047
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000356502d9067560c06adc9bdf30ac4b40a73a89ad057560c0ea74c53137ac4b40dedf4504087560c00097b66e39ac4b40fe5f75e4087560c07af365b334ac4b40ba1dd088087560c0031f285c34ac4b40fe2ec786097560c0470cf1fe2eac4b4011fc146c087560c07d53fdef2dac4b40e11b542c087560c0dc27ec472fac4b40fff27ffd067560c048f883262eac4b4074bc5d8a067560c017821c9430ac4b40356502d9067560c06adc9bdf30ac4b40
  bbox:
  - -131.6574129
  - 55.3451519
  - -131.6569431
  - 55.3455027
publishable: false
---

# 87000716 - First Lutheran Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.0/3.5/3.5/4.0/3.0), footprintProblem `wrong-shape`.

## Evidence (nomination Section 7, read; Photos viewed)

- "two story, wood frame building on a concrete foundation. A simple gable roof covers the single nave within, with an east-west transept at the north end"
- "tall, lancet windows on the second floor are arranged in groups of two and three"
- "Projecting from the southwest corner is a three-story tower... capped by a spire and a cross"
- Photo p.1: from west — white siding, steep gables, lancets, tower+spire right of nave.

## Match decision

Chosen f4e41ff9 by exact name match "First Lutheran Church" (score 42.1, edge 22.9m, 652m2); nearer 136m2 candidate at 17.8m rejected (house-size, unnamed). Footprint outline is the whole parish complex, footprintProblem=wrong-shape; nave/transept/tower modelled inside it.
footprintProblem: `wrong-shape` (provisional, sculptor assessment).

## Stages

1. Massing: nave + north transept + SW tower with pyramid spire.
2. Openings: gothic lancets over triple-hung ground windows on nave/transept, end stained-glass, tower entry/windows.
3. Materials/refinement: concrete foundation bands, tower cornice, spire cross, entry steps, chimney.

5. Judge fix (stage 5): tower mirrored from the south-east to the documented southwest corner, nave lancets and ground triple-hung windows regrouped in twos and threes with rectangular tracery frames, transept narrowed 19m to 16m, token roof chimney replaced by the tall chimney mass beside the transept gable in Photo p.1. Panelized walls, proud-box openings (incl. lancet heads) and wall baseColorFactor fix diagonal window clipping.

## Palette / heights

White 6-inch siding, dark shingle roof, dark glazing. Nave eave 7m, ridge 11.5m, spire 18m.

## Gaps

- Complex footprint wrong-shape; parish-house interior division not modelled.
- Lancet grouping simplified to even rhythm; stained glass as dark accent.

## Judge reviews

Independent judge 2026-12-30 (JUDGE.md): FAIL/held, mean 3.2. Stage-5 fix above addresses its largest discrepancy/fix list. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.0/3.5/3.5/4.0/3.0), footprintProblem `wrong-shape`.
