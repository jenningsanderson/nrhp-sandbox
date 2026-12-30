---
nrhp_ref: '72000192'
name: Alaska Native Brotherhood Hall
state: alaska
county: Sitka
city: Sitka
address: Katlean St.
gers_id: 8971e50a-26d4-414a-b51b-4301885205f7
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -135.34123184999999
lat: 57.0506831
eave_height_m: 8.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000192.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000192.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000192
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-e sculptor
  judge_agent: d583e4d2-cdba-44df-9f89-068dd7e77bb1
  fix_agent: dfb60357-7d28-4e7a-a4c4-618092454f28
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -135.34123184999999
  lat: 57.0506831
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e55bc41ce9ea60c0195f0f817e864c404150c994eaea60c0f306f3b281864c40bcaa58a1edea60c0a39641107b864c4060b65329ecea60c0c9ee5dde77864c40e55bc41ce9ea60c0195f0f817e864c40
  bbox:
  - -135.3415076
  - 57.0505331
  - -135.3409561
  - 57.0508331
publishable: false
---

# 72000192 - Alaska Native Brotherhood Hall

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.0/2.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'Approximately 40 x 60 feet... wood frame... two stories and an attic. The front [gable]'
- 'tin covered medium gable roof overhangs all four surfaces'; paired double-hung windows, central double-leaf entry in recessed surround
- Photo 1975: steep front gable, two-story front with paired windows, long side elevation to pier

## Match decision

named ANB Hall point-in-footprint, but 490m2/32x15m vs documented 40x60ft (223m2): footprint merges hall+pier/additions; documented block modeled inside footprint
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: documented 60x40ft two-story+attic block, medium gable.
2. Openings: paired front windows, seven-bay sides, central double entry.
3. Materials: pale siding, tin roof, entry hood/brackets, chimney.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.8, 0.76, 0.68, 1], roof [0.55, 0.57, 0.58, 1], accent [0.16, 0.18, 0.2, 1], texture siding. Eave 6.4m, total 9.6m.

## Gaps

- Footprint too-big: modeled documented 18.3x12.2m block centered in footprint; pier/addition mass not modeled

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent d583e4d2-cdba-44df-9f89-068dd7e77bb1): massing/openings/features/materials/footprint 3.0 / 3.0 / 2.5 / 3.0 / 2.0, mean 2.70, HELD, footprintProblem `too-big`.

Stage 5 fix 2026-12-30 (fix agent dfb60357-7d28-4e7a-a4c4-618092454f28, did not judge): hall raised on six rows of piles under the rear half plus pier deck/edge rail and pier piles over water, front-gable entry end with recessed double doors, surround, steps and gable/eave brackets, paired side windows, two-tone siding band; documented 40x60 ft kept, not inflated to 490 m2; proud openings, panelized walls, wall baseColorFactor; too-big kept.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.0/2.0), footprintProblem `too-big`.
