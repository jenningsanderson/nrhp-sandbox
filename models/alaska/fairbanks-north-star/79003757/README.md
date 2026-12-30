---
nrhp_ref: '79003757'
name: Wickersham House
state: alaska
county: Fairbanks North Star
city: Fairbanks
address: Alaskaland
gers_id: 64bbf8dc-7b0d-49bc-ac06-ef8dc80da3f0
status: finished
held_reason: null
lon: -147.77133354
lat: 64.83852951
eave_height_m: 3.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003757.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003757.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003757
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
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
  lon: -147.77133354
  lat: 64.83852951
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000a7e617caae7862c0ea40d653ab3550406d776a89b07862c085645cccaa3550401dcfc2f9af7862c026906d74a9355040dc419193ae7862c0f1790fe1a935504086634cb0ae7862c0d3776d25aa355040fd512f53ae7862c0cd898741aa355040c2acab5dae7862c0085d1d5baa3550400fd7c5c8ad7862c0a366fe87aa355040399b8e00ae7862c0dec3ca0dab355040ee7e7099ae7862c01a3b3cdfaa355040a7e617caae7862c0ea40d653ab355040
  bbox:
  - -147.7715499
  - 64.8384677
  - -147.7712139
  - 64.838582
publishable: true
---

# 79003757 - Wickersham House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 4.0/3.5/3.5/4.0/3.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- As built 1904: one-story cottage, essentially square floor plan, 720 sq ft total; moved 1967 to Alaskaland; restoration as period home museum, white picket fence/window boxes planned

## Match decision

named Judge James Wickersham House point-in 113.9m2/14.4x9.7m; documented one-story essentially square cottage 720sqft modeled inside, moved to Alaskaland/Pioneer Park 1967
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: square one-story cottage, gable roof, inset corner porch.
2. Openings: windows, front door.
3. Materials: light siding, dark roof, porch columns.

## Palette / heights

Wall [0.84, 0.82, 0.76, 1], roof [0.42, 0.4, 0.38, 1], accent [0.25, 0.28, 0.3, 1], texture clapboard. Eave 3.2m, total 5.6m.

## Gaps

- Footprint too-big vs 720sqft cottage (porch/additions traced); gable front + inset corner porch per photo

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 4.0/3.5/3.5/4.0/3.0), footprintProblem `too-big`.
