---
nrhp_ref: '86003234'
name: US Coast Guard and Geodetic Survey Seismological and Geomagnetic House
state: alaska
county: Sitka
city: Sitka
address: 210 Seward St.
gers_id: 9b82be41-78e2-40e9-96c1-cf5512fc8d85
status: finished
held_reason: null
lon: -135.33610167
lat: 57.05057596
eave_height_m: 5.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003234.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003234.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003234
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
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
  lon: -135.33610167
  lat: 57.05057596
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000c1012d5dc1ea60c0518ab1a778864c401dce5724c1ea60c07061dd7877864c40622d3e05c0ea60c02ee2e07778864c40f4ad6aa4c0ea60c08b3acec87b864c40440e5bc4c1ea60c038faf3c87a864c40e4a9fd8cc1ea60c0928daca179864c40c7a75bd1c1ea60c0b6ab466579864c4038ed73c6c1ea60c09808652b79864c4058422dbcc1ea60c039a407f478864c4038bf61a2c1ea60c0e0e8746a78864c40c1012d5dc1ea60c0518ab1a778864c40
  bbox:
  - -135.3361594
  - 57.050521
  - -135.33594
  - 57.0506526
publishable: true
---

# 86003234 - US Coast Guard and Geodetic Survey Seismological and Geomagnetic House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 4.0/3.5/3.5/3.5/3.5), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'two-story rectangular wood frame... gambrel-roofed cottage... approximately 36 by 26 feet... white with brown trim'
- 'covered front porch 7 by 8 feet... seven straight wood steps'; shed dormer east, pediment gable west
- Photo: white gambrel-end house, dark roof band, regular windows

## Match decision

named U.S. Coast and Geodetic Survey House 117m2 at 31m chosen; nearer 213m2 is Murray Apartments (separate district)
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 36x26ft two-story cottage, steep gambrel/gable roof.
2. Openings: four-bay fronts, covered entry porch with steps.
3. Materials: white clapboard, brown trim, shed dormer, chimney.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.88, 0.87, 0.83, 1], roof [0.34, 0.3, 0.27, 1], accent [0.36, 0.26, 0.18, 1], texture siding. Eave 5.4m, total 8.4m.

## Gaps

- Gambrel approximated by steep gable; footprint irregular (porches merged)

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent d583e4d2-cdba-44df-9f89-068dd7e77bb1): massing/openings/features/materials/footprint 2.5 / 3.0 / 3.0 / 3.5 / 3.5, mean 3.10, HELD, footprintProblem `none`.

Stage 5 fix 2026-12-30 (fix agent dfb60357-7d28-4e7a-a4c4-618092454f28, did not judge): true gambrel roof profile built (steep lower slope to break, shallow upper slope to ridge, gambrel end walls) replacing steep gable, with long shed dormer, apron eaves, covered porch and steps, per-elevation window counts rechecked; proud openings, panelized walls, wall baseColorFactor.

Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 4.0/3.5/3.5/3.5/3.5), footprintProblem `none`.
