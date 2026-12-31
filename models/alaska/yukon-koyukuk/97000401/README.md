---
nrhp_ref: '97000401'
name: Bettles Lodge
state: alaska
county: Yukon-Koyukuk
city: Bettles
address: Bettles Field, off Winter Trail, approximately 3.5 mi. E of Bettles
gers_id: ff0b6f30-5860-44ad-bd7e-5b2dae23d944
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: one-of-several'
lon: -151.518605975
lat: 66.9181663625
eave_height_m: 6.0
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000401.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000401.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000401
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  footprint_problem: one-of-several
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: one-of-several'
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: 0e8b06e9
  rejudge_agent: 3ce678a7-b133-4b50-b2c9-e302124a650b
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -151.518605975
  lat: 66.9181663625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f0a5f0a099f062c0130b218cc4ba50405d7bb0d69af062c05b05d616c3ba50406b49473998f062c0bb6f6bc1c1ba504018aaacb797f062c0a801de5dc2ba50406b35da6097f062c0d8576831c2ba504018f5ff6096f062c0ccbd1b66c3ba504088ec287398f062c001b73874c4ba5040c1f6ddbe98f062c0a224c918c4ba5040f0a5f0a099f062c0130b218cc4ba5040
  bbox:
  - -151.5189012
  - 66.9180759
  - -151.5183568
  - 66.9182463
publishable: false
---

# 97000401 - Bettles Lodge

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 2.5/3.5/3.0/3.5/2.5), footprintProblem `one-of-several`.

## Evidence (nomination Section 7, read; Photos viewed)

- Larger lodge: two-story log, shallow gable roof, ~32x58ft, long axis perpendicular to runway, concrete foundation, asphalt roof; smaller lodge 18x28ft parallel to airstrip
- 1970: two-thirds of first floor of left elevation covered by single-story log addition

## Match decision

named Bettles Lodge 250.3m2/19.7x18.0m at 16m; two lodge buildings (18x28ft and 32x58ft two-story log) + 1970 single-story log addition, footprint covers complex: one-of-several/too-big
footprintProblem: `one-of-several` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 32x58ft two-story log lodge + single-story addition.
2. Openings: two levels of windows, entry door.
3. Materials: log walls, shallow asphalt gable, concrete foundation band.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.45, 0.36, 0.26, 1], roof [0.38, 0.34, 0.3, 1], accent [0.16, 0.13, 0.1, 1], texture log. Eave 6.0m, total 7.8m.

## Gaps

- Smaller 18x28ft lodge building not separately modeled; addition side provisional

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

Roof lowered to shallow pitch (ridge 7.8→7.05 m), central dormer added, single-story addition extended to two-thirds of first floor with openings/door, smaller 18×28 ft lodge modeled as second volume (provisional placement).

Not addressed / residual: Smaller-lodge placement within complex footprint is provisional.

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 2.5/3.5/3.0/3.5/2.5), footprintProblem `one-of-several`.

## Judge reviews

Independent judge 186a4403 scored stage 3 2.5/3.5/2.5/3.5/2.5 = 2.90, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 2.5/3.5/3.0/3.5/2.5), footprintProblem `one-of-several`.
