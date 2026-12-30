---
nrhp_ref: '77000226'
name: Mills, W. P., House
state: alaska
county: Sitka
city: Sitka
address: 1 Maksoutoff St.
gers_id: c5b97ec7-22bc-4b55-b342-c7e1b2573d47
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -135.33339535
lat: 57.0482453
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000226.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000226.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000226
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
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
  lon: -135.33339535
  lat: 57.0482453
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000055223fd1abea60c0734122122a864c40e84f1bd5a9ea60c0ba2f67b62b864c4088163488aaea60c0176eafbb2f864c40f5e85784acea60c0d17f6a172e864c4055223fd1abea60c0734122122a864c40
  bbox:
  - -135.3335592
  - 57.0481589
  - -135.3332315
  - 57.0483317
publishable: false
---

# 77000226 - Mills, W. P., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.5/3.0/3.0/3.0/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'house is situated on an island 400 feet offshore'; massive Russian saltery stone foundation, courtyard within foundation walls
- 'high gabled roof, from which spring three off-center dormers'; gray walls, vermillion door
- Photo: gabled house on rocky island, dormers, trees, stone base

## Match decision

named W.P. Mills House exact-name candidate 230m2 despite NRHP point 201m away (island site point offset); name+size convergence
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: two-story block on massive stone saltery foundation, high gable.
2. Openings: five-bay fronts, central vermillion entry.
3. Materials: gray siding, dark roof, three off-center dormers, chimney.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.58, 0.57, 0.54, 1], roof [0.36, 0.34, 0.33, 1], accent [0.42, 0.4, 0.38, 1], texture siding. Eave 6.0m, total 9.9m.

## Gaps

- NRHP point 201m from named footprint (island); foundation courtyard simplified to stone base

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent d583e4d2-cdba-44df-9f89-068dd7e77bb1): massing/openings/features/materials/footprint 3.0 / 3.0 / 2.5 / 2.5 / 2.5, mean 2.70, HELD, footprintProblem `too-big`.

Stage 5 fix 2026-12-30 (fix agent dfb60357-7d28-4e7a-a4c4-618092454f28, did not judge): house cube modelled inside massive foundation walls with open courtyard void and courtyard floor (was solid plinth), three off-centre dormers with overhangs, glass sun porch to courtyard, vermillion restricted to great foundation door/house door (glazing and stone now roof mat, accent = vermillion); proud openings, panelized walls, wall baseColorFactor; too-big kept.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.5/3.0/3.0/3.0/2.5), footprintProblem `too-big`.
