---
nrhp_ref: '75002158'
name: Rainey's Cabin
state: alaska
county: Fairbanks North Star
city: College
address: University of Alaska campus
gers_id: 155354d2-dac6-4557-bdf5-835b8433a728
status: finished
held_reason: null
lon: -147.831784725
lat: 64.8589351
eave_height_m: 2.9
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75002158.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75002158.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75002158
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 4.0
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
  lon: -147.831784725
  lat: 64.8589351
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d906ee409d7a62c0bcc73e6df93650404413cda89e7a62c0ec62e476f9365040179d2cb59e7a62c0bd299b28f8365040c7e0174d9d7a62c08d8ef51ef8365040d906ee409d7a62c0bcc73e6df9365040
  bbox:
  - -147.8318735
  - 64.8588941
  - -147.831696
  - 64.8589761
publishable: true
---

# 75002158 - Rainey's Cabin

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.0/3.0/4.0/4.0), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- Log cabin painted red (originally varnished natural); shallow-pitch roof, north slope ~twice south; large double smoky-quartz fireplace; basement slab
- Photos: horizontal log walls, shallow gable roof wide eaves, small windows with white trim, large pointed-arch multi-pane window in gable end

## Match decision

nearest Museum of the North footprint rejected; reassigned named Rainey-Skarland Cabin 72m2/8.8x8.1m at -147.83179,64.85893 (~430m east of NRHP point) by name convergence
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: log cabin, shallow gable wide eaves.
2. Openings: small windows, gable pointed-arch window, door.
3. Materials: red log walls, white trim, quartz fireplace chimney.

## Palette / heights

Wall [0.55, 0.25, 0.2, 1], roof [0.4, 0.38, 0.36, 1], accent [0.85, 0.84, 0.8, 1], texture log. Eave 2.9m, total 4.3m.

## Gaps

- Asymmetric roof slopes simplified to symmetric gable; red paint per text (photos B/W)

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.0/3.0/4.0/4.0), footprintProblem `none`.
