---
nrhp_ref: '04001106'
name: Whitney Section House
state: alaska
county: Matanuska-Susitna
city: Wasilla
address: 3400 W. Neuser Dr.
gers_id: d8bd0bc3-8558-4d12-a700-a3e3897a6a2d
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -149.54481739999997
lat: 61.57773626666667
eave_height_m: 3.2
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001106.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001106.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001106
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-f sculptor
  judge_agent: null
  fix_agent: ba8df94a-da35-4289-a3af-9b282f7c436c
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.54481739999997
  lat: 61.57773626666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000225b4c2271b162c0548b8862f2c94e40367925246db162c0aebce47ff2c94e40b0e831256db162c024bf34fbf2c94e40398721286db162c059428875f4c94e402569482671b162c000112c58f4c94e409cca582371b162c030c912e7f2c94e40225b4c2271b162c0548b8862f2c94e40
  bbox:
  - -149.5450622
  - 61.5777095
  - -149.5445729
  - 61.5777728
publishable: false
---

# 04001106 - Whitney Section House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.1 (massing/openings/features/materials/footprint 3.0/3.5/3.5/3.5/2.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'rectangular, one-story frame buildings with open platform porches... roofs were gabled with eaves projecting and rafters exposed... double-sash windows evenly spaced'; T-shaped after 1930s bathroom addition
- 'originally measured 24 by 36 feet... 12 by 16 foot addition'; moved twice, now at Museum of Alaska Transportation and Industry, Wasilla
- Photo p.1: white siding, metal gable roof, tall double-sash windows, door on long wall, WHITNEY sign on gable, lower rear wing

## Match decision

nearest candidate 172m2/25.8x6.7m at 24m (museum site, 3400 W Neuser Dr) vs documented 24x36ft + 12x16ft addition (~98m2): footprint too-big/merged museum row, documented T/L house modeled inside it
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: documented main block + lower addition wing, gable roofs.
2. Openings: evenly spaced tall windows, long-wall door, platform porch.
3. Materials: white siding, metal roof, chimney, gable sign board.
4. Independent judge review (JUDGE.md), HELD 3.0/2.5/3.0/3.5/2.0 = 2.80.
5. Stage 5 fix: moved addition to rear (T-plan bathroom addition, was long-axis wing), removed door-overlapping window, platform porch with posts/steps, exposed rafter tails; footprint too-big kept. Candidate = stage 5.

## Palette / heights

Wall [0.86, 0.85, 0.81, 1], roof [0.52, 0.53, 0.52, 1], accent [0.18, 0.2, 0.22, 1], texture clapboard. Eave 3.2m, total 5.2m.

## Gaps

- Footprint too-big/merged; documented house centered in polygon, addition shown as east wing per photo; sign lettering not modeled

## Judge reviews

Independent judge (JUDGE.md): HELD, 3.0/2.5/3.0/3.5/2.0 = 2.80; footprintProblem `too-big`. Fix: Move addition to rear (T-plan), remove overlapping window, add platform porch with posts and exposed rafters; keep too-big/anchor unverified.

Stage-5 fix applied 2026-12-30 by fix agent: moved addition to rear (T-plan bathroom addition, was long-axis wing), removed door-overlapping window, platform porch with posts/steps, exposed rafter tails; footprint too-big kept. Openings are proud boxes and materials carry baseColorFactor from stage 5 (proud/baseColor).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.1 (massing/openings/features/materials/footprint 3.0/3.5/3.5/3.5/2.0), footprintProblem `too-big`.
