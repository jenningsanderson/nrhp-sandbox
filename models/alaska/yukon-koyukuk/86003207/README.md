---
nrhp_ref: '86003207'
name: Toklat Ranger Station--Pearson Cabin No. 4
state: alaska
county: Yukon-Koyukuk
city: Denali National Park & Preserve
address: Near the main branch of the Toklat River at Mile 53.8 W of Park Rd.
gers_id: b0f8f39d-1e42-4a7f-aeff-d008c9d1b3d1
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -150.04841225
lat: 63.51804285
eave_height_m: 2.5
total_height_m: 3.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003207.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003207.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003207
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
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
  lon: -150.04841225
  lat: 63.51804285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000803221418cc162c09da1b8e34dc24f40320ba30f8cc162c03ca7b45950c24f40f36b90ee8cc162c09b0b129150c24f4041930e208dc162c0fc05161b4ec24f40803221418cc162c09da1b8e34dc24f40
  bbox:
  - -150.0484772
  - 63.518002
  - -150.0483473
  - 63.5180837
publishable: false
---

# 86003207 - Toklat Ranger Station--Pearson Cabin No. 4

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- Round log cabin 10x12ft inside, low gable roof (split poles/sod/shiplap/asphalt), porch with stacked-log railing; cache and dog houses on site

## Match decision

Toklat Patrol Cabin footprint 45.1m2/8.4x5.3m at 15.7m chosen for Pearson Cabin No.4 (closer of the two Toklat refs claiming it; Upper Toklat No.24 at 55m left unmatched, duplicate GERS not shared); documented 10x12ft cabin + porch inside oversized footprint
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: small round-log cabin inside footprint.
2. Openings: windows, porch door.
3. Materials: log walls, low gable roof, porch railing, raised cache.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.45, 0.36, 0.26, 1], roof [0.38, 0.34, 0.3, 1], accent [0.16, 0.13, 0.1, 1], texture log. Eave 2.5m, total 3.7m.

## Gaps

- Footprint too-big (45 vs ~15m2 cabin+porch, likely includes cache/porch trace); same GERS also nearest named for Upper Toklat No.24 - assigned here by distance

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

Cache shrunk to small log cache on tall poles with gable cap (documented 10 ft poles); stacked-log porch railing added on three sides.

Not addressed / residual: Cache documented 40 ft east of cabin — kept near cabin inside footprint, so cache placement is compressed/provisional; duplicate-GERS assignment cannot be re-verified without index work (out of scope).

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-big`.

## Judge reviews

Independent judge 186a4403 scored stage 3 3.5/3.5/2.5/3.5/2.5 = 3.10, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-big`.
