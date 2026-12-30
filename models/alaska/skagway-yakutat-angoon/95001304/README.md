---
nrhp_ref: '95001304'
name: Thayer Lake North Shelter Cabin
state: alaska
county: Skagway-Yakutat-Angoon
city: Angoon
address: Admiralty Island National Monument
gers_id: fa3372b3-a82a-451f-b0fb-5a3da98ed500
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: unsure-match'
lon: -134.411531525
lat: 57.689216200000004
eave_height_m: 2.0
total_height_m: 3.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001304.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001304.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001304
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  footprint_problem: unsure-match
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: unsure-match'
  sculptor_agent: tranche-f sculptor
  judge_agent: null
  fix_agent: ba8df94a-da35-4289-a3af-9b282f7c436c
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -134.411531525
  lat: 57.689216200000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007f5f6dd62acd60c066063b0f38d84c402b0252512bcd60c05439ed2939d84c40edc1ffb12bcd60c031d9d36938d84c405b6fe5362bcd60c043a6214f37d84c407f5f6dd62acd60c066063b0f38d84c40
  bbox:
  - -134.4115839
  - 57.6891879
  - -134.4114792
  - 57.6892445
publishable: false
---

# 95001304 - Thayer Lake North Shelter Cabin

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.0/3.0/3.0/3.5/2.5), footprintProblem `unsure-match`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'three-sided Adirondack style shelter cabin... Admiralty Island Canoe Route' (CCC); shake walls/roof, peeled log superstructure
- Photo p.1: shake gable/shed roof with raised rear slope, vertical shake side walls, dark open front

## Match decision

only Overture candidate within search radius: isolated 19m2/5.2x3.8m footprint 52m from NRHP point, size consistent with shelter cabin; flagged unsure-match
footprintProblem: `unsure-match` (judge-confirmed 2026-12-30).

## Stages

1. Massing: small three-sided shelter, shed shake roof.
2. Openings: open front, log posts.
3. Materials: shake walls/roof, bunk platform.
4. Independent judge review (JUDGE.md), HELD 2.0/2.0/2.0/3.0/2.5 = 2.30.
5. Stage 5 fix: rebuilt open three-sided shelter: front wall/fake slab/gable removed, shed+raised-rear shake roof, log posts/lintel/diagonal braces, visible bunk; unsure-match kept. Candidate = stage 5.

## Palette / heights

Wall [0.54, 0.46, 0.36, 1], roof [0.48, 0.43, 0.37, 1], accent [0.15, 0.13, 0.11, 1], texture shingle. Eave 2.0m, total 3.3m.

## Gaps

- Unsure-match (52m, sole isolated footprint); open front as dark panel, shed roof simplified to gable

## Judge reviews

Independent judge (JUDGE.md): HELD, 2.0/2.0/2.0/3.0/2.5 = 2.30; footprintProblem `unsure-match`. Fix: Remove front wall, shed+raised-rear roof, log posts/braces, bunk; confirm this isolated footprint is the cabin.

Stage-5 fix applied 2026-12-30 by fix agent: rebuilt open three-sided shelter: front wall/fake slab/gable removed, shed+raised-rear shake roof, log posts/lintel/diagonal braces, visible bunk; unsure-match kept. Openings are proud boxes and materials carry baseColorFactor from stage 5 (proud/baseColor).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.0/3.0/3.0/3.5/2.5), footprintProblem `unsure-match`.
