---
nrhp_ref: '80000745'
name: Anchorage City Hall
state: alaska
county: Anchorage
city: Anchorage
address: 524 W. 4th Ave.
gers_id: 4827450c-948e-43e8-8b1b-b9057a2f53b8
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -149.89256696363637
lat: 61.2182163909091
eave_height_m: 7.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000745.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000745.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000745
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: d8a0a799
  rejudge_agent: 01bc377e-d08e-4625-8600-a605ccec0789
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.89256696363637
  lat: 61.2182163909091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000006094a0bf90bc62c0681c8fbeee9b4e406120634994bc62c086634cb0ee9b4e401f5fe74b94bc62c0ff8bb15deb9b4e4038f350808dbc62c034153d4beb9b4e40be83447f8dbc62c09f211cb3ec9b4e400253bc808dbc62c01432a193ef9b4e404636a15a8ebc62c06e35eb8cef9b4e40cfd4905d8ebc62c0f09d3d3cf09b4e40b36785d88fbc62c0de605e36f09b4e400458e4d78fbc62c00828c3a7ef9b4e40da03adc090bc62c0206a91a3ef9b4e406094a0bf90bc62c0681c8fbeee9b4e40
  bbox:
  - -149.8931026
  - 61.2181181
  - -149.8922726
  - 61.2182689
publishable: false
---

# 80000745 - Anchorage City Hall

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. No render.png saved yet; tranche-level render check was by contact sheet/sample. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 4.0/3.5/3.5/3.5/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- Cast-concrete 2-story city hall, main block 54x78ft plus front projection 8x32ft pedimented, round-arch doorway with fanlight, dentil cornices, simulated rustication, west fire wing 35x35ft plus 35ft extension
- Photo: white classical block, pedimented center projection, arched door, regular windows

## Match decision

named Historic City Hall footprint 598m2/45.3x17.6m at 2.8m, h8.21, merged with west fire wing; documented main block + projection + fire wing modeled inside
footprintProblem: `too-big` (judge-confirmed 2026-12-30; merged footprint).

## Stages

1. Massing: main block + pedimented projection + fire wing inside footprint.
2. Openings: regular windows, round-arch door with fanlight.
3. Materials: white cast concrete, rusticated base, dentil cornice band.

## Palette / heights

Wall [0.88, 0.87, 0.83, 1], roof [0.46, 0.45, 0.43, 1], accent [0.22, 0.24, 0.26, 1], texture stucco. Eave 7.2m, total 9.6m.

## Gaps

- Merged footprint; pediment as low pyramid; dentils as cornice band

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 2.90 (massing/openings/features/materials/footprint 3.0/3.0/2.5/3.5/2.5), footprintProblem `too-big`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Pedimented front projection centred on the front facade at documented 8x32 ft with a true triangular pediment (was at the end with pyramid cap), round-arch door with fanlight, flanking windows; dentil cornice row and simulated rustication lines; front windows regularised around the projection; fire wing split into 35 ft wing + lower 35 ft extension with seam, regular windows and arched apparatus door.

Unaddressed / still open: Footprint merged/too-big (598 m2) unchanged; overall main-block depth still approximate.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 4.0/3.5/3.5/3.5/2.5), footprintProblem `too-big`.
