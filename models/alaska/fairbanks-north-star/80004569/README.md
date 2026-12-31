---
nrhp_ref: '80004569'
name: Oddfellows House
state: alaska
county: Fairbanks North Star
city: Fairbanks
address: 825 1st Ave.
gers_id: 968b912c-f067-4fed-be97-3e865d0308b0
status: finished
held_reason: null
lon: -147.72743628571428
lat: 64.84442844285715
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004569.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004569.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004569
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: null
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -147.72743628571428
  lat: 64.84442844285715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000800000061c1fd80477762c0e911fea0093650405fb939f0457762c07d83e5be0b3650409d3b0b8c467762c01ed7d0170c36504068fa360e467762c04d2abfb10c365040f17e81c5467762c0885979130d365040e690d442497762c01391aba2093650404c2e6b07487762c072ca92ef0836504061c1fd80477762c0e911fea009365040
  bbox:
  - -147.727693
  - 64.8442954
  - -147.7272874
  - 64.8445481
publishable: true
---

# 80004569 - Oddfellows House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.5/3.0/3.5/4.0), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- Two-story horizontal shiplap, peaked corrugated metal roof; rear drops to one story + boiler shed; entrance set back ~15ft; bathhouse receiving room/hallway to boiler shed, clinic fronting First Avenue

## Match decision

NRHP point lat 64.8709 wrong (~3km north, no candidates); reassigned footprint at published coordinates 64.84444,-147.72750, 825 1st Ave at Cowles (Wikipedia Oddfellows Hall Fairbanks, checked 2026-12-30), 219m2/28x10.1m long bathhouse plan fits
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: two-story front block, one-story rear + boiler shed.
2. Openings: two levels windows, set-back entry.
3. Materials: shiplap, corrugated peaked roof.

## Palette / heights

Wall [0.76, 0.7, 0.6, 1], roof [0.52, 0.53, 0.52, 1], accent [0.28, 0.26, 0.24, 1], texture clapboard. Eave 6.2m, total 8.8m.

## Gaps

- Reassignment by published coordinates/address; front/rear orientation provisional

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.5/3.0/3.5/4.0), footprintProblem `none`.
