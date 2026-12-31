---
nrhp_ref: '99001027'
name: Anchorage Depot
state: alaska
county: Anchorage
city: Anchorage
address: 411 W. First Ave.
gers_id: a81cc7c7-b3eb-48b8-922a-48e558248a5b
status: finished
held_reason: null
lon: -149.89044277692307
lat: 61.221624923076924
eave_height_m: 7.2
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001027.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001027.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001027
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  footprint_problem: none
  held_reason: null
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.89044277692307
  lat: 61.221624923076924
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000db73f45377bc62c07582ecab619c4e40c719790f86bc62c0b010678f619c4e4077291a1086bc62c06b42ffa95d9c4e40b1cc11e882bc62c0ac037ba75d9c4e40c90ee0e382bc62c0d65416855d9c4e40d41632b27fbc62c0acd568835d9c4e40b6a1629c7fbc62c0b2ac45555d9c4e40a2009bbd7dbc62c0ee68d25c5d9c4e40ab1386b77dbc62c03b90508e5d9c4e405e937f777cbc62c0ca4a38995d9c4e40181b04677abc62c00002d6aa5d9c4e4059dc7f647abc62c09af4adc55d9c4e40e794db5177bc62c041f163cc5d9c4e40db73f45377bc62c07582ecab619c4e40
  bbox:
  - -149.8913651
  - 61.2215983
  - -149.8895654
  - 61.2217307
publishable: true
---

# 99001027 - Anchorage Depot

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. Rendered with `pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo textures. Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.7 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/4.5), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- 338x45ft Moderne concrete depot: original 3-story 218x45ft center, 1948 two-story end additions 60x42ft each, central entrance 45x45ft stepped, wings 70x45ft, flat roof
- 6/9 first-floor and 6/6 upper recessed windows
- Photos: long white Moderne depot, stepped central entrance block, regular recessed windows, flat roof

## Match decision

named Anchorage Rail Depot footprint 1319m2/96.5x14.5m at 7.1m, h7.88; documented 338x45ft depot converges
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: long depot bar + stepped central entrance on named footprint.
2. Openings: regular recessed windows two floors, central doors.
3. Materials: white Moderne concrete, flat roof, cornice band, canopy.

## Palette / heights

Wall [0.88, 0.87, 0.83, 1], roof [0.48, 0.47, 0.45, 1], accent [0.2, 0.23, 0.27, 1], texture stucco. Eave 7.2m, total 11.2m.

## Gaps

- End additions same height as wings in model; recessed windows as proud openings per stage-5 lesson

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.7 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/4.5), footprintProblem `none`.
