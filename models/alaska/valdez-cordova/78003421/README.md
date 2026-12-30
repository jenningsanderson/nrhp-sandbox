---
nrhp_ref: '78003421'
name: McCarthy General Store
state: alaska
county: Valdez-Cordova
city: McCarthy
address: Kennecott and Sholai Sts.
gers_id: fc075c69-8448-4f16-94ed-38aaebc1eed0
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-small'
lon: -142.9207806
lat: 61.434782775
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003421.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003421.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003421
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
  footprint_problem: too-small
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-small'
  sculptor_agent: tranche-e sculptor
  judge_agent: a944f5f9-991c-45f9-b1de-d98dd2cf608c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -142.9207806
  lat: 61.434782775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000acadd85f76dd61c056a1dc11a9b74e403ad5b55178dd61c099b047f2a6b74e40f844e8b177dd61c0ac3b16dba4b74e406a1d0bc075dd61c0d46cd4f9a6b74e40acadd85f76dd61c056a1dc11a9b74e40
  bbox:
  - -142.9209374
  - 61.4347185
  - -142.9206238
  - 61.4348471
publishable: false
---

# 78003421 - McCarthy General Store

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.0/2.0), footprintProblem `too-small`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'two story frame with single story wing... total front 47 feet; two-story section 56 ft long'; false-front store
- 'entrance diagonal slash... second story rooming house, separate front entrance'; painted tongue-and-groove
- Photo: false-front two-story store with signage, one-story wing, metal gable roof behind parapet

## Match decision

named McCarthy-Kennicott Historical Museum (store reused as museum) 119m2; documented front 47ft/depth 56ft = 239m2, footprint half
footprintProblem: `too-small` (provisional, sculptor assessment).

## Stages

1. Massing: two-story store block, gable roof behind false front.
2. Openings: storefront door/windows at front gable end, rooming windows above/sides.
3. Materials: weathered painted siding, metal roof, false-front parapet.

5. Judge fix (stage 5): added documented single-storey south wing (47 ft total front, 56 ft deep main), diagonal-slash NW corner entrance with triangular overhang, separate upstairs front entrance with landing, false-front masthead + front/north sign bands; side/rear windows reduced to sparse photo evidence; too-small footprint flag kept. Panelized walls, proud-box openings and wall baseColorFactor fix diagonal window clipping and tan-wall rendering in centroid-sorted viewers.

## Palette / heights

Wall [0.72, 0.66, 0.56, 1], roof [0.48, 0.47, 0.45, 1], accent [0.18, 0.17, 0.16, 1], texture siding. Eave 6.4m, total 8.2m.

## Gaps

- Footprint too-small (half documented depth); NRHP point 168m from named footprint; wing merged

## Judge reviews

Independent judge 2026-12-30 (JUDGE.md): HELD, mean 2.70. Stage-5 fix above addresses its largest discrepancy/fix instructions. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.0/2.0), footprintProblem `too-small`.
