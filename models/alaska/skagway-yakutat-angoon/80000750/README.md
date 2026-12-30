---
nrhp_ref: '80000750'
name: St. John the Baptist Chapel
state: alaska
county: Skagway-Yakutat-Angoon
city: Naknek
address: In Naknek
gers_id: 86a31602-598e-49d3-b43c-6c6873861b73
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: unsure-match'
lon: -157.010186525
lat: 58.727776500000004
eave_height_m: 3.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000750.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000750.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000750
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  footprint_problem: unsure-match
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: unsure-match'
  sculptor_agent: tranche-f sculptor
  judge_agent: null
  fix_agent: ba8df94a-da35-4289-a3af-9b282f7c436c
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -157.010186525
  lat: 58.727776500000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000167a0e7654a063c0cda090532a5d4d40c68c4bb053a063c0ffc64384245d4d40e54c6e6f52a063c052abf93b255d4d404f8afb3453a063c02085460b2b5d4d40167a0e7654a063c0cda090532a5d4d40
  bbox:
  - -157.0103102
  - 58.7276769
  - -157.0100629
  - 58.7278761
publishable: false
---

# 80000750 - St. John the Baptist Chapel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.5 (massing/openings/features/materials/footprint 4.0/4.0/3.5/4.0/2.0), footprintProblem `unsure-match`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'nave and altar... rectangular chamber measuring approximately 30'3" in length by 19'2" in width, lighted by four 6-light window sashes on each of the north and south walls'
- 'entry vestibule... approximately 10'3" square' at west end; 'low-angle gable roof... galvanized metal'; 'single prominent R.O. high cross' near ridge midpoint
- Photo p.1: white horizontal siding, metal gable roof, lower vestibule left, bell on elevated uncovered platform by vestibule, Orthodox cross on ridge

## Match decision

candidate 1 (188m2, 20.4x9.2m) at 34m chosen over 539m2 cannery-scale candidate 0 at 24m; documented chapel ~71m2, so footprint is too large/merged and identity is not certain; NPS county field places Naknek chapel in Skagway-Yakutat-Angoon census (Bristol Bay in nomination)
footprintProblem: `unsure-match` (judge-confirmed 2026-12-30).

## Stages

1. Massing: documented nave + west vestibule, low gable metal roofs.
2. Openings: four windows each long wall, vestibule door.
3. Materials: white siding, galvanized roof, Orthodox cross, bell platform.
4. Independent judge review (JUDGE.md), HELD 3.5/3.5/3.5/4.0/2.0 = 3.30.
5. Stage 5 fix: lowered roof pitch (nave ridge 5.6->5.0, vestibule 4.2->3.9), shrank sashes to small 6-light proportions (0.75w, 1.5-2.7); footprint unsure-match kept, identity/anchor unverified. Candidate = stage 5.

## Palette / heights

Wall [0.88, 0.87, 0.83, 1], roof [0.55, 0.56, 0.55, 1], accent [0.2, 0.22, 0.24, 1], texture clapboard. Eave 3.6m, total 7.0m.

## Gaps

- Footprint unsure-match/too large: documented 12.3x5.8m chapel modeled inside 20.4x9.2m candidate; bell approximated as cylinder on platform

## Judge reviews

Independent judge (JUDGE.md): HELD, 3.5/3.5/3.5/4.0/2.0 = 3.30; footprintProblem `unsure-match`. Fix: Rematch/verify identity and anchor in Naknek (also resolve Skagway census vs Bristol Bay nomination county); lower roof pitch, shrink sashes to 6-light proportions.

Stage-5 fix applied 2026-12-30 by fix agent: lowered roof pitch (nave ridge 5.6->5.0, vestibule 4.2->3.9), shrank sashes to small 6-light proportions (0.75w, 1.5-2.7); footprint unsure-match kept, identity/anchor unverified. Openings are proud boxes and materials carry baseColorFactor from stage 5 (proud/baseColor).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.5 (massing/openings/features/materials/footprint 4.0/4.0/3.5/4.0/2.0), footprintProblem `unsure-match`.
