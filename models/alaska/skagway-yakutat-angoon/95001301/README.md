---
nrhp_ref: '95001301'
name: Lake Guerin West Shelter Cabin
state: alaska
county: Skagway-Yakutat-Angoon
city: Angoon
address: Admiralty Island National Monument
gers_id: b4a53f62-8081-45f4-9399-7dba183714ee
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: unsure-match'
lon: -134.3434701
lat: 57.649028775000005
eave_height_m: 2.1
total_height_m: 3.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001301.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001301.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001301
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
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
  lon: -134.3434701
  lat: 57.649028775000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c5049035feca60c09d24a7c013d34c405d8d4704feca60c0384bc97212d34c4013a57334fdca60c05045e0fe12d34c407b1cbc65fdca60c049de944d14d34c40c5049035feca60c09d24a7c013d34c40
  bbox:
  - -134.3435314
  - 57.6490005
  - -134.3434088
  - 57.6490571
publishable: false
---

# 95001301 - Lake Guerin West Shelter Cabin

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.0/3.5/3.0/3.5/2.0), footprintProblem `unsure-match`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'three-sided Adirondack style shelter... peeled log superstructure and shake walls and roof' (CCC canoe route)
- Photo p.1: shake-sided shelter, open front with diagonal braces, two-slope shake roof with raised rear section

## Match decision

only Overture candidate within search radius: isolated 29m2/6.2x4.7m footprint 112m from NRHP point; identity inferred, flagged unsure-match
footprintProblem: `unsure-match` (judge-confirmed 2026-12-30).

## Stages

1. Massing: three-sided shelter block, shed shake roof.
2. Openings: open front, log posts.
3. Materials: shake walls/roof, bunk platform.
4. Independent judge review (JUDGE.md), HELD 1.5/2.0/1.5/3.0/2.0 = 2.00.
5. Stage 5 fix: rebuilt open three-sided shelter (broken/floating gable roof gone): shed+raised-rear shake roof, log posts/lintel/diagonal braces, visible bunk; unsure-match kept. Candidate = stage 5.

## Palette / heights

Wall [0.55, 0.47, 0.37, 1], roof [0.47, 0.42, 0.36, 1], accent [0.16, 0.14, 0.12, 1], texture shingle. Eave 2.1m, total 3.4m.

## Gaps

- Unsure-match (112m, sole isolated footprint); braces simplified, open front as dark panel, shed roof simplified to gable

## Judge reviews

Independent judge (JUDGE.md): HELD, 1.5/2.0/1.5/3.0/2.0 = 2.00; footprintProblem `unsure-match`. Fix: Rebuild open-front three-sided form with shed/clerestory shake roof, log posts/braces; fix roof geometry and re-render; verify identity.

Stage-5 fix applied 2026-12-30 by fix agent: rebuilt open three-sided shelter (broken/floating gable roof gone): shed+raised-rear shake roof, log posts/lintel/diagonal braces, visible bunk; unsure-match kept. Openings are proud boxes and materials carry baseColorFactor from stage 5 (proud/baseColor).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.0/3.5/3.0/3.5/2.0), footprintProblem `unsure-match`.
