---
nrhp_ref: '66000025'
name: Russian Bishop's House
state: alaska
county: Sitka
city: Sitka
address: Lincoln and Monastery Sts.
gers_id: 1196750a-2e0a-4dc4-8259-80a12e75625d
status: finished
held_reason: null
lon: -135.3312374333333
lat: 57.051428275
eave_height_m: 7.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000025.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000025.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000025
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
  footprint_problem: none
  held_reason: null
  sculptor_agent: tranche-e sculptor
  judge_agent: d583e4d2-cdba-44df-9f89-068dd7e77bb1
  fix_agent: dfb60357-7d28-4e7a-a4c4-618092454f28
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -135.3312374333333
  lat: 57.051428275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000a82105aa9aea60c0b50dedad92864c40a2050da29aea60c0df30766792864c40c4f06cea97ea60c0557545df93864c40292ca7f397ea60c0ba0ca43094864c40df9ff76b97ea60c04f289f7994864c40cdec4ed297ea60c0d0285dfa97864c40ff36305e98ea60c07dceddae97864c409a12ff6698ea60c065e833fb97864c402529441b9bea60c01823128596864c408a4d75129bea60c0068a0e3796864c402dc665819bea60c02aa8a8fa95864c40abb9371a9bea60c0d92b877192864c40a82105aa9aea60c0b50dedad92864c40
  bbox:
  - -135.3314826
  - 57.0513429
  - -135.3309841
  - 57.0515131
publishable: true
---

# 66000025 - Russian Bishop's House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/3.5), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'two-story log structure, 42 feet in width and 63 feet in length' divided 'lengthwise into nine bays'
- 'A hip roof... covered the house'; end 'galleries... extended the full width... fourteen feet in depth', board-and-batten
- Photos: two-story nine-bay front, small casement windows, hip roof, lower end galleries

## Match decision

named Russian Bishops House 1.3m, 390m2; main block+galleries in footprint outline
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 20.7x14.2m two-story main block + lower end galleries, hip roof.
2. Openings: nine bays both long faces, central entry.
3. Materials: weathered log/board siding, dark hip roof, cornice band, chimneys.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.78, 0.72, 0.6, 1], roof [0.3, 0.32, 0.3, 1], accent [0.14, 0.16, 0.18, 1], texture log. Eave 7.6m, total 10.2m.

## Gaps

- Gallery roof form simplified to shed slopes; log color from B/W photos

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent d583e4d2-cdba-44df-9f89-068dd7e77bb1): massing/openings/features/materials/footprint 3.5 / 3.5 / 3.0 / 3.5 / 3.5, mean 3.40, HELD, footprintProblem `none`.

Stage 5 fix 2026-12-30 (fix agent dfb60357-7d28-4e7a-a4c4-618092454f28, did not judge): galleries rebuilt full-width (14 ft each, 63+14+14 ft verified) with subordinate shed roofs tight to the 63x42 ft main block, board-and-batten end battens, casement transom bars on all nine bays both floors, gallery entry stair; proud openings, panelized walls, wall baseColorFactor.

Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/3.5), footprintProblem `none`.
