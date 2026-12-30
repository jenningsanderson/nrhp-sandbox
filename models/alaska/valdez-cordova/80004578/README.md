---
nrhp_ref: '80004578'
name: St. Michael the Archangel Church
state: alaska
county: Valdez-Cordova
city: Cordova
address: In Cordova
gers_id: fc8de3a4-837c-4783-9af5-bdab7853aed4
status: finished
held_reason: null
lon: -145.7443804
lat: 60.542458775
eave_height_m: 3.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004578.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004578.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004578
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  footprint_problem: too-big
  held_reason: null
  sculptor_agent: tranche-e sculptor
  judge_agent: a944f5f9-991c-45f9-b1de-d98dd2cf608c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -145.7443804
  lat: 60.542458775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000818d356dd03762c0d253e41071454e40af1c6b90d33762c0b4b002d770454e40a3e47a80d33762c0045aba826d454e407555455dd03762c0b6bc72bd6d454e40818d356dd03762c0d253e41071454e40
  bbox:
  - -145.7445757
  - 60.5424045
  - -145.7441851
  - 60.542513
publishable: true
---

# 80004578 - St. Michael the Archangel Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.7 (massing/openings/features/materials/footprint 4.0/3.5/4.0/4.0/3.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'rectangular shape medium gable roof, modest entry vestibule echoing main roof; north/south walls three double hung 12-pane sashes each'
- 'squared cupola pyramidal roof, high cross; second cross over west gable'; white church
- Photo: white steep-gabled church, entry vestibule, small cupola with cross, snow

## Match decision

named St Michael the Archangel Church exact-name 238m2 despite point 239m away
footprintProblem: `none` (provisional, sculptor assessment).

## Stages

1. Massing: steep-gabled rectangular nave + west entry vestibule.
2. Openings: three 12-pane windows each long wall, arched altar window, west door.
3. Materials: white siding, dark roof, squared cupola with cross.

5. Judge fix (stage 5): nave shrunk to documented 44x23 ft interior scale (13.4x7.0 m) inside oversize footprint with vestibule inside footprint, rectangular 12-pane double-hung side sashes (three per long wall), extra arched/gable windows removed, two boarded east altar windows, second (west gable) and third (above door) crosses added, heights rescaled; too-big footprint flag kept. Panelized walls, proud-box openings and wall baseColorFactor fix diagonal window clipping and tan-wall rendering in centroid-sorted viewers.

## Palette / heights

Wall [0.88, 0.87, 0.83, 1], roof [0.38, 0.37, 0.36, 1], accent [0.2, 0.26, 0.34, 1], texture siding. Eave 5.2m, total 11.6m.

## Gaps

- NRHP point 239m from named footprint; cupola position approximated at ridge center

## Judge reviews

Independent judge 2026-12-30 (JUDGE.md): HELD, mean 3.50. Stage-5 fix above addresses its largest discrepancy/fix instructions. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.7 (massing/openings/features/materials/footprint 4.0/3.5/4.0/4.0/3.0), footprintProblem `too-big`.
