---
nrhp_ref: '80004575'
name: Van Gilder Hotel
state: alaska
county: Kenai Peninsula
city: Seward
address: 307 Adams St.
gers_id: 2c4eab4f-925c-4da1-a327-4c21ad9d4421
status: finished
held_reason: null
lon: -149.44116175
lat: 60.1030449
eave_height_m: 10.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004575.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004575.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004575
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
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
  lon: -149.44116175
  lat: 60.1030449
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004738d2be1eae62c0f7144a70340d4e404a46cec21eae62c0f52d73ba2c0d4e402af74c401dae62c00d7041b62c0d4e40c7c90e3b1dae62c00f57186c340d4e404738d2be1eae62c0f7144a70340d4e40
  bbox:
  - -149.441255
  - 60.102927
  - -149.4410682
  - 60.1031628
publishable: true
---

# 80004575 - Van Gilder Hotel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. Rendered with `pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo textures. Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.9 (massing/openings/features/materials/footprint 4.0/3.5/3.5/4.0/4.5), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- 3-story reinforced concrete hotel, stucco south/west, white with deep maroon trim, flat roof with cornice
- Arched front entrance with canopy, hotel name embossing on facade
- Photos: white 3-story block, regular dark windows, arched corner entrance with rounded canopy, parapet cornice

## Match decision

exact-name The Van Gilder Hotel pool footprint 266m2/26.0x10.3m vs documented 34x85ft (10.4x25.9m): dimension convergence, NRHP point offset ~202m
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 3-story flat-roof concrete block on named footprint.
2. Openings: regular 8-bay windows, arched entrance.
3. Materials: white stucco, maroon trim/cornice, entrance canopy, sign board.

## Palette / heights

Wall [0.9, 0.88, 0.84, 1], roof [0.4, 0.38, 0.36, 1], accent [0.32, 0.1, 0.14, 1], texture stucco. Eave 10.2m, total 11.0m.

## Gaps

- Name embossing shown as sign board without lettering; canopy squared

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.9 (massing/openings/features/materials/footprint 4.0/3.5/3.5/4.0/4.5), footprintProblem `none`.
