---
nrhp_ref: '80004567'
name: Joslin, Falcon, House
state: alaska
county: Fairbanks North Star
city: Fairbanks
address: 413 Cowles St.
gers_id: 1f6ac4a4-56d1-4bec-95c9-7db763df12f2
status: finished
held_reason: null
lon: -147.7302370625
lat: 64.8429988625
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004567.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004567.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004567
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: null
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -147.7302370625
  lat: 64.8429988625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007acd06f45d7762c0592b7f63f43550400baa57db5e7762c0a6dc3301f53550404c09771d607762c03ce75dabf335504053e9279c5d7762c0550152f6f1355040b9f9ebba5c7762c03ceaf9e4f23550407791f8cb5d7762c04e0d349ff33550406e39f29b5d7762c0fa53f4d1f3355040fc9419255e7762c04dc57c2ff43550407acd06f45d7762c0592b7f63f4355040
  bbox:
  - -147.7304828
  - 64.8428932
  - -147.7300696
  - 64.8430789
publishable: true
---

# 80004567 - Joslin, Falcon, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.5/3.0/3.5/4.0), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- 2.5-story frame, shiplap drop siding, medium hip roof boxed eaves, hipped-gable dormer; single-story east room + north wing 5.5x6.4m; screened porch 6x2.4m; facade 15.8m incl. garage; concrete chimney

## Match decision

nearest footprint 181.6m2/20.4x12.7m at 0.5m; documented 2.5-story frame house + east room/north wing/screened porch fits
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 2.5-story hip-roof house + east room.
2. Openings: two levels windows, dormer, porch door.
3. Materials: drop siding, boxed eaves, screened porch, chimney.

## Palette / heights

Wall [0.8, 0.76, 0.68, 1], roof [0.4, 0.39, 0.37, 1], accent [0.3, 0.3, 0.32, 1], texture clapboard. Eave 6.4m, total 9.4m.

## Gaps

- Wing/porch sides provisional

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.5/3.0/3.5/4.0), footprintProblem `none`.
