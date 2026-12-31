---
nrhp_ref: '02001460'
name: Copper River and Northwestern Railway Bunkhouse and Messhouse
state: alaska
county: Valdez-Cordova
city: Chitina
address: Third St.
gers_id: a8930c6c-57db-4d52-b897-80cfb540078d
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: one-of-several'
lon: -144.435968425
lat: 61.5153976
eave_height_m: 3.2
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001460.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001460.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001460
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  footprint_problem: one-of-several
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: one-of-several'
  sculptor_agent: tranche-e sculptor
  judge_agent: a944f5f9-991c-45f9-b1de-d98dd2cf608c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -144.435968425
  lat: 61.5153976
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ce28a787f20d62c06e5809ccf9c14e4039a8b349f40d62c0a43db901fac14e40ebdc5960f40d62c06a17d34cf7c14e40660d839ef20d62c034322317f7c14e40ce28a787f20d62c06e5809ccf9c14e40
  bbox:
  - -144.4360811
  - 61.5153531
  - -144.4358557
  - 61.5154421
publishable: false
---

# 02001460 - Copper River and Northwestern Railway Bunkhouse and Messhouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.0/3.5/4.0/2.5), footprintProblem `one-of-several`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'messhouse one story hip roofed 26 x 30 ft with enclosed porch; bunkhouse larger, faces west, single-story rectangular... two rooms 23 x 25 ft'
- 'tongue and groove siding painted Kennecott red with white trim'; metal over cedar shake bunkhouse roof; board-and-batten foundation skirt; 4/4 and 6/6 sash, two brick chimneys
- Photo: red one-story hip/gable buildings by pond, white-trimmed windows

## Match decision

106m2 at 22m assumptive bunkhouse; messhouse second building not in this footprint, flagged
footprintProblem: `one-of-several` (provisional, sculptor assessment).

## Stages

1. Massing: one-story rectangular bunkhouse, hip roof.
2. Openings: five-bay fronts, central entry porch.
3. Materials: Kennecott red siding, white trim, metal roof, two brick chimneys.

5. Judge fix (stage 5): bunkhouse rebuilt at documented two-room dims (20x25 + 23x25 ft, 13.1x7.6 m) with enclosed 4x14 ft porch and gable (not messhouse hip) roof, windows cut to documented six 4/4 + eight 6/6 sash with door/window overlaps removed, red board-and-batten skirt; messhouse remains the flagged second unmodelled building (one-of-several). Panelized walls, proud-box openings and wall baseColorFactor fix diagonal window clipping and tan-wall rendering in centroid-sorted viewers.

## Palette / heights

Wall [0.58, 0.22, 0.16, 1], roof [0.45, 0.44, 0.42, 1], accent [0.9, 0.89, 0.85, 1], texture siding. Eave 3.6m, total 5.6m.

## Gaps

- One-of-several: bunkhouse only; messhouse/outhouses/caches not modeled; identity assumptive

## Judge reviews

Independent judge 2026-12-30 (JUDGE.md): HELD, mean 2.80. Stage-5 fix above addresses its largest discrepancy/fix instructions. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.0/3.5/4.0/2.5), footprintProblem `one-of-several`.
