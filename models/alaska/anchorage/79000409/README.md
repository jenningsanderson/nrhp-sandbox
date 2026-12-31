---
nrhp_ref: '79000409'
name: Campus Center
state: alaska
county: Anchorage
city: Anchorage
address: University Drive
gers_id: 1583461a-8308-4e9f-80fa-6e827dd6aedd
status: finished
held_reason: null
lon: -149.80363910526316
lat: 61.19094886315789
eave_height_m: 7.6
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000409.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000409.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000409
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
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
  lon: -149.80363910526316
  lat: 61.19094886315789
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000200000014000000747b4963b4b962c0b2b8ffc874984e40aaa8b008b4b962c0f4797bc674984e40faaf181ab4b962c066b49fd67e984e402b8fc93db8b962c0ef3b86c77e984e40ddda7866b8b962c028b517d176984e408bc7a06ebbb962c05234c5d276984e408634cfb6bfb962c0117349d576984e407a13e8b8bfb962c0a0e238f06a984e4080f4a853b9b962c0b72407ec6a984e40ab03c534b8b962c0236530eb6a984e40d4827236b8b962c0335f14f362984e40d4f94be6b3b962c0a4a42ce862984e4077ff0efbb3b962c0a557b9066c984e40862ef2fcb3b962c081f167d36c984e40aa60f998b4b962c05772bad16c984e40ba9168b8b7b962c087f656c96c984e40ec3a0ac6b7b962c006e56cf074984e40233dfb80b6b962c0cafacdc474984e4062838593b4b962c01ef928c874984e40747b4963b4b962c0b2b8ffc874984e4009000000630f481db8b962c00d80023972984e4060a527d1b7b962c0e300553772984e40e94317d4b7b962c0f058220670984e40e5b67d8fbab962c03e528e1370984e405c188e8cbab962c031fac04472984e40361da622bab962c072bb3c4272984e40506d7022bab962c0e86f9dda74984e4099afdc1cb8b962c0bef0efd874984e40630f481db8b962c00d80023972984e40
  bbox:
  - -149.8046536
  - 61.1905184
  - -149.8032104
  - 61.1913708
publishable: true
---

# 79000409 - Campus Center

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. No render.png saved yet; tranche-level render check was by contact sheet/sample. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.5/4.0/3.5/3.0), footprintProblem `one-of-several`.

## Evidence (nomination Section 7, read; Photos viewed)

- Student Union 113ft square 2-story plus two 73ft-square 3-story dormitories, all 25ft tall, on podium, white stucco/precast, bronze glass vertical strips alternating white panels, free-standing square columns, flat roofs in common plane
- Photo: long low modern block, vertical fins/glass strips, flat roof

## Match decision

candidate 1 named Atwood Center / Atwood North / Atwood South Residential Halls, 3710m2 polygon with courtyard hole at 0.7m; three-building complex modeled, flagged one-of-several; candidate 0 recreation hall rejected
footprintProblem: `one-of-several` (judge-confirmed 2026-12-30).

## Stages

1. Massing: union + two dormitory blocks on podium inside footprint.
2. Openings: bronze vertical glass strips alternating white panels.
3. Materials: white stucco/precast, flat roofs common plane.

## Palette / heights

Wall [0.88, 0.87, 0.84, 1], roof [0.5, 0.49, 0.47, 1], accent [0.35, 0.26, 0.16, 1], texture stucco. Eave 7.6m, total 8.3m.

## Gaps

- One-of-several complex: three blocks approximated inside courtyard polygon, podium slab simplified, diagonal arrangement approximate

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 2.50 (massing/openings/features/materials/footprint 2.5/2.5/2.0/3.0/2.5), footprintProblem `one-of-several`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Rebuilt on the cruciform axis: 113 ft square Student Union at the head, two 73 ft square residence halls as opposite arms (was diagonal), all 25 ft with flat roofs in ONE common plane and white fascias (was hip/pyramid caps); podium extensions per text per building (was one oversize slab); monumental stair at the crossing; free-standing square columns on stair-court facades plus matching opposite rows; projecting bronze-glass strips alternating white precast panels; union two window floors, halls three.

Unaddressed / still open: One-of-several: footprint covers only part of the complex; documented cruciform scale kept, so model extends well beyond the single outline.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.5/4.0/3.5/3.0), footprintProblem `one-of-several`.
