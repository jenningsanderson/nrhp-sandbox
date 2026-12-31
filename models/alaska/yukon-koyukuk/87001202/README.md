---
nrhp_ref: '87001202'
name: Slaven, Frank, Roadhouse
state: alaska
county: Yukon-Koyukuk
city: Eagle
address: Left bank of the Yukon River 1/4 mi. from the mouth of Coal Creek
gers_id: 4aa8dad5-27b4-4655-a2a9-fe2558ed1cf3
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -143.122735975
lat: 65.350415125
eave_height_m: 5.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001202.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001202.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001202
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: 0e8b06e9
  rejudge_agent: 3ce678a7-b133-4b50-b2c9-e302124a650b
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -143.122735975
  lat: 65.350415125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000daf4b1ccece361c033dbba406e5650400f780547eee361c080a6142a6e565040d48d661beee361c0bdc799266c565040ba5adda0ece361c0a59cd43c6c565040daf4b1ccece361c033dbba406e565040
  bbox:
  - -143.1228366
  - 65.350351
  - -143.1226353
  - 65.3504793
publishable: false
---

# 87001202 - Slaven, Frank, Roadhouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.5/3.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- 21x21x19ft two-story log portion + 16ft-deep two-story frame addition enclosing former overhang; arctic entry at south gable; two windows each level flanking south doorway

## Match decision

no candidates near NRHP point; reassigned named Slaven's Roadhouse footprint 114m2/13.6x8.4m at -143.12274,65.35042 (~750m from NRHP point, near McGregor point; NRHP points appear offset) by name convergence; documented two-story log+frame roadhouse modeled inside
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: two-story log block + frame addition, gable roofs.
2. Openings: two levels of windows, gable door.
3. Materials: log walls, arctic entry, chimney.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.45, 0.36, 0.26, 1], roof [0.38, 0.34, 0.3, 1], accent [0.16, 0.13, 0.1, 1], texture log. Eave 5.8m, total 7.6m.

## Gaps

- Reassignment by name only (NRHP point ~750m away); log/frame junction and arctic-entry end provisional

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

Frame addition differentiated (pale siding + siding lines) from log block (log courses); arctic entry rebuilt with walls, gable roof, door and steps; addition windows both levels.

Not addressed / residual: No exterior photo in cache (interiors/cache only): openings and entry end remain unverified; named-footprint reassignment ~750 m from NRHP point unchanged.

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.5/3.0), footprintProblem `too-big`.

## Judge reviews

Independent judge 186a4403 scored stage 3 3.5/3.5/3/3/3 = 3.20, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.5/3.0), footprintProblem `too-big`.
