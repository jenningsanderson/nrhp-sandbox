---
nrhp_ref: '82004901'
name: Davis, Mary Lee, House
state: alaska
county: Fairbanks North Star
city: Fairbanks
address: 410 Cowles St.
gers_id: a27488a9-6df3-42a4-8931-9b90ef923d30
status: finished
held_reason: null
lon: -147.731000475
lat: 64.843324975
eave_height_m: 3.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004901.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004901.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004901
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
  footprint_problem: too-big
  held_reason: null
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -147.731000475
  lat: 64.843324975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000024bd0397627762c0f2dd9c00f9355040179348ec647762c0df837c75fa355040fbc9181f667762c05d35cf11f9355040eea309ca637762c03aef5a9df735504024bd0397627762c0f2dd9c00f9355040
  bbox:
  - -147.731216
  - 64.8432382
  - -147.7307849
  - 64.8434118
publishable: true
---

# 82004901 - Davis, Mary Lee, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 4.0/3.5/3.5/3.5/3.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- 32x48ft 1.5-story frame bungalow, wood-drop siding, overhanging eaves, low hip tin roof, two hip-roofed dormers, leaded-glass storm sash

## Match decision

point-in-footprint 196.3m2/16.8x11.8m; documented 32x48ft 1.5-story bungalow (143m2) modeled inside, CB2
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 1.5-story bungalow low hip roof + porch.
2. Openings: windows, two dormers, front door.
3. Materials: drop siding, tin hip roof, overhanging eaves.

## Palette / heights

Wall [0.78, 0.72, 0.62, 1], roof [0.5, 0.51, 0.5, 1], accent [0.28, 0.3, 0.32, 1], texture clapboard. Eave 3.8m, total 6.4m.

## Gaps

- Footprint too-big (porch/garage traced); dormer/porch side provisional

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 4.0/3.5/3.5/3.5/3.5), footprintProblem `too-big`.
