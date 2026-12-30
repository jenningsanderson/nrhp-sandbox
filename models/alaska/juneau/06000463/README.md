---
nrhp_ref: '06000463'
name: Juneau Memorial Library
state: alaska
county: Juneau
city: Juneau
address: 114 W. Fourth St.
gers_id: 4f64581e-871a-4feb-a113-4764f1f78246
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-small'
lon: -134.41298383333333
lat: 58.30321216666667
eave_height_m: 6.9
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000463.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000463.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000463
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-small
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-small'
  sculptor_agent: tranche-d sculptor
  judge_agent: 2e7c0c4f-c372-4fd7-9001-dd0f8d3175c6
  fix_agent: 6c6bd4a1-43ce-4310-952a-8300edf5e647
  rejudge_agent: 38095a8f-44e4-4822-93de-9d174575d9a0
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -134.41298383333333
  lat: 58.30321216666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ccd1e3f736cd60c0f4c308e1d1264d405ab741ed37cd60c0a19dd32cd0264d40f5f1d07737cd60c025b03907cf264d401955867137cd60c0f52b9d0fcf264d404966f50e37cd60c08ba9f413ce264d40a33ec91d36cd60c03cd862b7cf264d40ccd1e3f736cd60c0f4c308e1d1264d40
  bbox:
  - -134.413077
  - 58.303164
  - -134.412856
  - 58.30328
publishable: false
---

# 06000463 - Juneau Memorial Library

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.1 (massing/openings/features/materials/footprint 3.0/3.5/3.5/3.5/2.0), footprintProblem `too-small`.

## Evidence (nomination Section 7, read; Photos viewed)

- "two story, concrete building with Neo-Classical Revival architectural elements, and a side gable wood-framed, low pitch roof"
- "A full height pedimented porch intersects the facade... Centered in the gable above the porch is a circular, red marble inlay"
- "cornice and wide dentil frieze are below the pediment. They continue across the front and side elevations"
- Photo p.2: front elevation — pedimented porch, flagpoles, low gable; p.1 hillside setting.

## Match decision

Chosen 4f64581e point-in-footprint score 90, but 84m2/10.1x9.3m is small for a two-story library; footprintProblem=too-small. 1,072m2 candidate 9.1m away rejected (merged capitol-area block).
footprintProblem: `too-small` (judge-confirmed 2026-12-30).

## Stages

1. Massing: main block, low side gable, pedimented porch.
2. Openings: front/side/back windows, inset entry door.
3. Materials/refinement: porch columns, cornice/frieze, red marble roundel+panels, steps, base.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Pale concrete, dark low-pitch roof, red marble accent. Eave 4.6m, ridge 6.6m.

## Gaps

- Footprint too-small; building modelled at footprint scale, proportions from photos.
- Totem poles/flagpoles on lawn not modelled (non-contributing objects).

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent 2e7c0c4f-c372-4fd7-9001-dd0f8d3175c6): massing/openings/features/materials/footprint 2.5 / 3.0 / 3.5 / 3.0 / 2.0, mean 2.80, HELD, footprintProblem `too-small`.

Stage 5 fix 2026-12-30 (fix agent 6c6bd4a1-43ce-4310-952a-8300edf5e647, did not judge): documented two storeys at full height inside the too-small footprint (eave 4.6->6.9 m, low-pitch side gable ridge 8.0 m, full-height pedimented porch to 8.3 m; plan stays footprint-scale); red marble now its own accent material - pediment roundel, four panels above the entrance, 1951 square inlay (glazing moved to roof mat); dentil row, basement glass-block rows, NE trabeated 18-pane window (3x6) added; openings proud, panelized walls, wall baseColorFactor.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.1 (massing/openings/features/materials/footprint 3.0/3.5/3.5/3.5/2.0), footprintProblem `too-small`.
