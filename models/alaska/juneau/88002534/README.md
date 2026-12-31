---
nrhp_ref: '88002534'
name: Mayflower School
state: alaska
county: Juneau
city: Douglas
address: St. Ann's and Savikko Sts.
gers_id: 1db83236-1056-4c37-b3a2-98776ca3c0b1
status: finished
held_reason: null
lon: -134.392333675
lat: 58.275275225
eave_height_m: 6.9
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002534.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002534.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002534
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: null
  sculptor_agent: tranche-d sculptor
  judge_agent: 2e7c0c4f-c372-4fd7-9001-dd0f8d3175c6
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -134.392333675
  lat: 58.275275225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a924fc9c8ccc60c0b35593f139234d401aac938e8dcc60c00feac7cb3f234d400ad39c618fcc60c0aa10ea7d3e234d407ffb3a708ecc60c0e33b8ca438234d40a924fc9c8ccc60c0b35593f139234d40
  bbox:
  - -134.3925026
  - 58.2751661
  - -134.3921647
  - 58.2753844
publishable: true
---

# 88002534 - Mayflower School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.8 (massing/openings/features/materials/footprint 4.0/3.5/3.5/4.0/4.0), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- "two-and-one-half story, wood frame structure... long building with its axis oriented in a NW-SE direction... corrugated metal, gable roof and extended eaves with enclosed soffits"
- "On the south side there is a Palladian window in the center of the gable"
- "west, main door has fluted pilasters supporting a swan's neck pediment... north end... pediment with a half-round arch... sunburst motif elliptical window"
- Photos pp.1-2: white bevel-sided school, metal gable roof, regular 6/6 windows, small cupola/vent.

## Match decision

Chosen 1db83236 nearest at 1.6m (score 38.4, margin 21.9), 287m2/21.0x13.8m; footprintProblem=none.
footprintProblem: `none` (provisional, sculptor assessment).

## Stages

1. Massing: long rectangular block, gable roof, east shed addition.
2. Openings: 6/6 window rows, Palladian gable window, north/west entries, fire door.
3. Materials/refinement: foundation/cornice bands, door pilasters+pediment, steps, fire escape, chimney, cupola.

## Palette / heights

White bevel siding, galvanized corrugated roof. Eave 6.9m, ridge 10.2m.

## Gaps

- Banked-slope floor levels simplified to flat grade.
- Swan-neck pediment approximated with small gable.

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.8 (massing/openings/features/materials/footprint 4.0/3.5/3.5/4.0/4.0), footprintProblem `none`.
