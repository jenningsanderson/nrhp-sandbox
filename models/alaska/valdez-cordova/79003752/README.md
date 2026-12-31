---
nrhp_ref: '79003752'
name: McCarthy Power Plant
state: alaska
county: Valdez-Cordova
city: McCarthy
address: At McCarthy Creek
gers_id: 941ecbc5-4d84-4c3f-ba34-59a4003e6e44
status: finished
held_reason: null
lon: -142.92705035
lat: 61.4319925
eave_height_m: 8.6
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003752.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003752.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003752
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: null
  sculptor_agent: tranche-e sculptor
  judge_agent: a944f5f9-991c-45f9-b1de-d98dd2cf608c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -142.92705035
  lat: 61.4319925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005040c9d3a8dd61c0f7065f984cb74e4073cb587eaadd61c0f5b86fb54eb74e40647f34f7abdd61c00f971c774ab74e4041f4a44caadd61c011e50b5a48b74e405040c9d3a8dd61c0f7065f984cb74e40
  bbox:
  - -142.9272419
  - 61.4318955
  - -142.9268588
  - 61.4320895
publishable: true
---

# 79003752 - McCarthy Power Plant

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 4.0/3.0/3.5/3.5/3.5), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'three story, 60 long by 40 wide, distinctive clerestory roof'; painted green with white trim; corrugated metal roof
- 'small stair/eave front door; east smaller addition removed; garage doors northeast'; boarded windows
- Photo: tall three-story wood industrial block, clerestory monitor roof, weathered siding

## Match decision

point-in-footprint 226m2 St Elias Mountain Guides = documented 60x40ft power plant reused; named Old Motherlode 110m2 at 20m is half-size, rejected
footprintProblem: `none` (provisional, sculptor assessment).

## Stages

1. Massing: three-story 60x40ft block + clerestory monitor.
2. Openings: seven-bay fronts three floors, clerestory windows, front door.
3. Materials: green siding, white trim, corrugated metal roofs.

## Palette / heights

Wall [0.34, 0.46, 0.34, 1], roof [0.5, 0.5, 0.48, 1], accent [0.9, 0.89, 0.85, 1], texture siding. Eave 8.6m, total 13.8m.

## Gaps

- Clerestory monitor simplified; east addition gone per text, not modeled

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 4.0/3.0/3.5/3.5/3.5), footprintProblem `none`.
