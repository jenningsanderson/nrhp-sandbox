---
nrhp_ref: '05001196'
name: Constitution Hall
state: alaska
county: Fairbanks North Star
city: Fairbanks
address: University of Alaska Fairbanks campus
gers_id: ce7d1c24-85cf-4f01-86a0-0f6df79f96fa
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -147.82206690625
lat: 64.8573741875
eave_height_m: 9.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001196.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001196.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001196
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
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: 0e8b06e9
  rejudge_agent: 3ce678a7-b133-4b50-b2c9-e302124a650b
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -147.82206690625
  lat: 64.8573741875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000108013654a7a62c09359187de03650403e71a5434c7a62c0fe7c00f7e136504023f02ce64c7a62c0d45c1377e1365040826b932f4d7a62c0b6b9313de13650406f568eda4e7a62c0c2a6cea3e236504045ffba89507a62c028165344e13650409ed4f25e507a62c0bca71721e13650409ff133e44e7a62c0764309e9df365040e0ac776e507a62c0b84fd88fde365040259694bb4f7a62c0659934fcdd3650404e9cdcef507a62c030a017eedc36504069adc32c4f7a62c0a2197a7adb365040ac8b80af4d7a62c006f357c8dc365040fc36c4784d7a62c02a9b28f8dc365040fc08b2544d7a62c047270120dd3650402c2e8eca4d7a62c0650ffe8fdd365040108013654a7a62c09359187de0365040
  bbox:
  - -147.82238
  - 64.8571459
  - -147.8215814
  - 64.857583
publishable: false
---

# 05001196 - Constitution Hall

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- Two-story reinforced concrete, asymmetrical; full basement; L-shaped single-story wrap on south/southwest; one-story rear extension; vestibule in southern wing
- Photos: flat roof, regular window bays with vertical fins on long facade, large stair window at one end, low entrance wing

## Match decision

point-in Wood Center 5992m2 rejected; named Constitution Hall candidate 1, 862.7m2/47.6x35.8m h~12.7 at 39.2m chosen by name; documented two-story concrete hall + L-shaped single-story wrap modeled inside
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: two-story hall + L-shaped one-story wrap.
2. Openings: bay windows both floors, end stair window, vestibule door.
3. Materials: concrete panels, vertical fins, flat roofs.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.82, 0.8, 0.75, 1], roof [0.45, 0.45, 0.44, 1], accent [0.2, 0.22, 0.25, 1], texture concrete. Eave 9.0m, total 9.4m.

## Gaps

- Footprint too-big for hall alone (campus trace); wrap/vestibule orientation provisional

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

Vertical fins deepened and carried on both long sides and ends; large glazed stair bay with mullion grid at east end; vestibule entry canopy.

Not addressed / residual: 862.7 m² campus footprint too big; wrap/vestibule orientation provisional.

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-big`.

## Judge reviews

Independent judge 186a4403 scored stage 3 3.5/3.5/3/3.5/2.5 = 3.20, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-big`.
