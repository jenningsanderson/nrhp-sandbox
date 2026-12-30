---
nrhp_ref: '96000095'
name: F. E. Company Manager's House
state: alaska
county: Fairbanks North Star
city: Fairbanks
address: 757 Illinois St.
gers_id: c97b88e8-57bb-40d3-bbf7-189835499f02
status: finished
held_reason: null
lon: -147.7160214
lat: 64.8529216888889
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000095.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000095.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000095
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: null
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: 0e8b06e9
  rejudge_agent: 3ce678a7-b133-4b50-b2c9-e302124a650b
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -147.7160214
  lat: 64.8529216888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a00000046973787eb7662c06000868a96365040e43e8397ea7662c025198398953650404419aa62ea7662c0ba933e639536504029e384aee97662c0787302e4953650401a587d64e97662c0ef78ee989536504053db977de87662c078e62f3e96365040ad3a06bfe87662c06605758096365040d954826ae87662c042e7dabc9636504077aede97e97662c0832ff1ec9736504046973787eb7662c06000868a96365040
  bbox:
  - -147.716251
  - 64.8528679
  - -147.7158711
  - 64.8530228
publishable: true
---

# 96000095 - F. E. Company Manager's House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/4.0), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- 30x48ft Colonial Revival, shallow T plan leg 9.5x20ft rear/south, third floor under gable roof, north front elevation, one-story garage/laundry, fan-shaped leaded sash over panel door

## Match decision

nearest candidate 37.4m tiny 36.7m2 rejected; reassigned footprint at published coords 64.85292,-147.71608, 757 Illinois St (Wikipedia F.E. Company Manager's House, checked 2026-12-30), 167m2/16.2x14.2m fits documented 30x48ft house + T leg
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 30x48ft Colonial Revival + rear T leg.
2. Openings: two levels windows, dormers, fanlight door.
3. Materials: light siding, asphalt gable, entry portico.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.84, 0.82, 0.76, 1], roof [0.38, 0.37, 0.36, 1], accent [0.3, 0.32, 0.34, 1], texture clapboard. Eave 6.6m, total 9.8m.

## Gaps

- Reassignment by published coords/address; garage/laundry wing not modeled

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

Entry rebuilt as open one-story portico (columns + pediment gable) with fanlight disc over panel door and steps; T-leg lowered to one story; shutters on front windows; rear dormers; one-story garage/laundry wing west with roof balustrade and garage door.

Not addressed / residual: Garage wing placement provisional (west, per text).

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/4.0), footprintProblem `none`.

## Judge reviews

Independent judge 186a4403 scored stage 3 3/3.5/2.5/3.5/4 = 3.30, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/4.0), footprintProblem `none`.
