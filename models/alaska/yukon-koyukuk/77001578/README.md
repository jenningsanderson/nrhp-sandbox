---
nrhp_ref: '77001578'
name: Mission Church
state: alaska
county: Yukon-Koyukuk
city: Arctic Village
address: E fork of Chandalar River
gers_id: 9d324536-4ecb-4305-82b0-335ea2f190f1
status: finished
held_reason: null
lon: -145.53834805
lat: 68.12895420000001
eave_height_m: 3.2
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001578.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001578.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001578
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  footprint_problem: too-big
  held_reason: null
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: 0e8b06e9
  rejudge_agent: 3ce678a7-b133-4b50-b2c9-e302124a650b
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -145.53834805
  lat: 68.12895420000001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000190a33c8383162c0d3e2e71a4108514009efbc9e393162c0024ddfc6410851404a1d2e833b3162c074f45377400851405938a4ac3a3162c0458a5ccb3f085140190a33c8383162c0d3e2e71a41085140
  bbox:
  - -145.5385147
  - 68.1288937
  - -145.5381814
  - 68.1290147
publishable: true
---

# 77001578 - Mission Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/3.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- Log church originally 17x17ft, extended to ~17x26ft rectangular; vestibule extended upward to ~25ft bell tower; added room 12x8ft; medium gable roof
- Photo: horizontal log walls, open belfry stage under pyramidal cap with finial cross, door in tower base and side wall

## Match decision

named Mission Church, point-in-footprint, 81.8m2/13.1x6.2m, score 115; documented log church ~17x26ft + vestibule extended to ~25ft bell tower + 12x8ft added room fits footprint
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: log nave + tall vestibule bell tower + side room.
2. Openings: nave windows, tower and side doors.
3. Materials: log walls/roof, belfry posts, finial cross.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.45, 0.36, 0.26, 1], roof [0.38, 0.34, 0.3, 1], accent [0.16, 0.13, 0.1, 1], texture log. Eave 3.2m, total 9.4m.

## Gaps

- Open belfry approximated with corner posts under pyramidal cap; added-room position provisional

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

Rebuilt tower top as open belfry: solid vestibule to 4.6 m, four corner posts, bell, rails, shallower pyramidal cap, finial cross; total 9.4→8.0 m.

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/3.5), footprintProblem `too-big`.

## Judge reviews

Independent judge 186a4403 scored stage 3 3/3.5/3/3.5/3.5 = 3.30, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/3.5), footprintProblem `too-big`.
