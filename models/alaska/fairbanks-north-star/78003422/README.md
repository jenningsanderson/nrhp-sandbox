---
nrhp_ref: '78003422'
name: Federal Building
state: alaska
county: Fairbanks North Star
city: Fairbanks
address: Cushman St. and 3rd Ave.
gers_id: 78aec87c-6055-4dc0-9fe3-d1e327454e91
status: finished
held_reason: null
lon: -147.7215343
lat: 64.84296655
eave_height_m: 12.0
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003422.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003422.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003422
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  - 4.5
  footprint_fit: 4.5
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
  lon: -147.7215343
  lat: 64.84296655
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001c3746fc147762c02326f26ef635504028c7aefe197762c0354f649cf53550408b3f40ad187762c0a964a5eeef355040cc7a3194137762c03705e8adf03550401c3746fc147762c02326f26ef6355040
  bbox:
  - -147.7219232
  - 64.8427693
  - -147.72114
  - 64.8431661
publishable: true
---

# 78003422 - Federal Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 3.5/3.0/3.0/4.0/4.5), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- Rectangular 128x92ft concrete, three full floors + small 4th/5th penthouse areas; paired double-hung windows per bay; projecting one-story vestibule with three doors; pilaster/spandrel ornament
- Photos: flat-roofed 3-story block, regular paired windows, central projecting entry

## Match decision

point-in-footprint 1179.9m2/40.8x30.8m h~12.3; documented rectangular 128x92ft (39x28m) concrete federal building fits footprint
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 128x92ft three-story block + penthouse + vestibule.
2. Openings: paired windows 3 floors, three entry doors.
3. Materials: concrete, spandrel banding, flat roof.

## Palette / heights

Wall [0.82, 0.8, 0.75, 1], roof [0.45, 0.45, 0.44, 1], accent [0.2, 0.22, 0.25, 1], texture concrete. Eave 12.0m, total 14.6m.

## Gaps

- Penthouse simplified single block; vestibule side provisional

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 3.5/3.0/3.0/4.0/4.5), footprintProblem `none`.
