---
nrhp_ref: '97001585'
name: Sourdough Inn
state: alaska
county: Yukon-Koyukuk
city: Fort Yukon
address: Jct. of First and Sled Sts.
gers_id: b9b4b77b-1c93-4df5-b630-84e962f03f5e
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-small'
lon: -145.270770675
lat: 66.563303075
eave_height_m: 7.6
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001585.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001585.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001585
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
  footprint_problem: too-small
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-small'
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: 0e8b06e9
  rejudge_agent: 3ce678a7-b133-4b50-b2c9-e302124a650b
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -145.270770675
  lat: 66.563303075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001da8f864aa2862c0647d5e4c0ea45040528a0c61ab2862c09ade0f890ca45040c1f572e9a92862c0f4401a040ca4504071c394eda82862c0883fd4c70da450401da8f864aa2862c0647d5e4c0ea45040
  bbox:
  - -145.2709203
  - 66.5632334
  - -145.2706211
  - 66.5633727
publishable: false
---

# 97001585 - Sourdough Inn

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-small`.

## Evidence (nomination Section 7, read; Photos viewed)

- Balloon-frame three-story building ~24x48ft; shiplap siding; corrugated galvanized metal roof; gable roof with central wall dormers each side, third floor under gable
- False front with flagpole extending ~12ft above it, mounted between two windows; rear addition two-story, extends ~15ft beyond building length, 24ft wide

## Match decision

nearest footprint 114.2m2/13.1x8.7m at 5.2m; documented 24x48ft three-story inn + two-story rear addition extending ~15ft (total ~19.2m long) exceeds footprint length: too-small, inn compressed to footprint
footprintProblem: `too-small` (judge-confirmed 2026-12-30).

## Stages

1. Massing: three-story inn + rear addition, gable roofs.
2. Openings: three levels of windows, false-front door/windows.
3. Materials: shiplap, galvanized roof, wall dormers, false front + flagpole.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.8, 0.76, 0.68, 1], roof [0.55, 0.57, 0.56, 1], accent [0.25, 0.24, 0.22, 1], texture clapboard. Eave 7.6m, total 13.8m.

## Gaps

- Footprint too-small: documented length compressed; false-front end provisional

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

Total height 13.8→11.5 m (ridge/false front/flagpole lowered), third-floor side row removed so wall dormers carry it, rear addition lengthened toward documented ~19.2 m total with regular bays.

Not addressed / residual: Footprint too small for 24×48 ft + rear addition: modeled length overhangs footprint, mismatch flagged; rematch needed for footprint fit.

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-small`.

## Judge reviews

Independent judge 186a4403 scored stage 3 3.5/3/3.5/3.5/2.5 = 3.20, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-small`.
