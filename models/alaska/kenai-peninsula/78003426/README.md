---
nrhp_ref: '78003426'
name: Holy Transfiguration of Our Lord Chapel
state: alaska
county: Kenai Peninsula
city: Ninilchik
address: Sterling Hwy.
gers_id: 26ce3a9e-8fea-476f-b092-a254127f6496
status: finished
held_reason: null
lon: -151.6652538666667
lat: 60.05023035
eave_height_m: 4.3
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003426.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003426.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003426
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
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
  lon: -151.6652538666667
  lat: 60.05023035
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000b7ad77c949f562c0a4ef24d86e064e40aaa0fda34af562c0c7d9740470064e4089be71084bf562c09eea35e26e064e40e9c946314af562c063be17ba6d064e4060877b764af562c0da22c4f06c064e40ef7211df49f562c0ab8aba206c064e403a025da049f562c03f30ecd56c064e401f11532249f562c0e64647286c064e40ff1a5aae48f562c0759fd2776d064e40ef8cb62a49f562c00f4af3226e064e405e96c0f748f562c0f7bf6db76e064e40a52b7d8d49f562c0fdd8c9856f064e40b7ad77c949f562c0a4ef24d86e064e40
  bbox:
  - -151.6654093
  - 60.0501748
  - -151.6651222
  - 60.0502935
publishable: true
---

# 78003426 - Holy Transfiguration of Our Lord Chapel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. Rendered with `pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo textures. Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 4.0 (massing/openings/features/materials/footprint 4.0/3.5/4.0/4.0/4.5), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- Modified cruciform chapel about 20x50ft, white shiplap, dark shingles, 12-light double-hung windows
- West tower, transept octagonal tower and east end each with onion dome and Orthodox cross; open west porch
- Photos: white cruciform church, three small onion domes with crosses, dark gable roofs

## Match decision

point-in named Holy Transfiguration of Our Lord footprint 107m2/16.0x10.8m, cruciform plan matches nomination
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: cruciform nave/transept + west tower + east end on footprint.
2. Openings: tall windows long walls, west door under porch.
3. Materials: white shiplap, dark shingles, three onion domes with Orthodox crosses.

## Palette / heights

Wall [0.9, 0.89, 0.85, 1], roof [0.32, 0.33, 0.34, 1], accent [0.2, 0.22, 0.24, 1], texture clapboard. Eave 4.3m, total 10.6m.

## Gaps

- Onion domes approximated with octagonal cones; porch extends slightly beyond footprint west edge per photo

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 4.0 (massing/openings/features/materials/footprint 4.0/3.5/4.0/4.0/4.5), footprintProblem `none`.
