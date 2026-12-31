---
nrhp_ref: '80000741'
name: St. John the Theologian Church
state: alaska
county: Aleutian Islands
city: Perryville
address: In Perryville
gers_id: 27cf2d7c-421e-4888-a1eb-59a835ad6091
status: finished
held_reason: null
lon: -159.145170125
lat: 55.911631925
eave_height_m: 3.5
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000741.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000741.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000741
quality:
  verdict: PASS
  score: 4.1
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 3.5
  - 4.0
  - 4.0
  - 4.5
  footprint_fit: 4.5
  footprint_problem: none
  held_reason: null
  sculptor_agent: tranche-c sculptor
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -159.145170125
  lat: 55.911631925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fbc9181fa6e463c0cf9e701bb2f44b40ef045669a6e463c0c99fb998b0f44b40c4dca458a4e463c0b9dedb99aef44b40ebf1310ea4e463c0539d691db0f44b40fbc9181fa6e463c0cf9e701bb2f44b40
  bbox:
  - -159.1453399658203
  - 55.91157150268555
  - -159.14501953125
  - 55.911685943603516
publishable: true
---

# 80000741 - St. John the Theologian Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures.

## Evidence (nomination Section 7, read; Photos, viewed)

- "long rectangular shape, with the altar extension at the east end and the vestibule extension at the west end. The three elements total 57'6\" in overall length, with each segment, from west to east, measuring, successively, 8'1\", 36'7\", and 12'9\"; and, in width, 13'3\", 18'8\", and 13'"
- "altar (east) section is covered by a medium angle hip roof, the main (nave) section by a medium angle gable roof, and the vestibule by a medium angle hip roof. The walls are covered by a novelty siding... roof surfaces are shingled"
- "single octagonal cupola and spiring R.O. cross which rises from its low-angle octagonal pyramidal roof"
- Photo p.1: white novelty siding, dark shingle roofs, vestibule double door with icon above, tall narrow nave windows, octagonal cupola with low pyramidal cap and cross

## Match decision

Candidate 27cf2d7c named 'St. John the Theologian Church', 2.5 m from NRHP point, score 62.5, accepted. 17.1 x 5.6 m rectangle matches documented 57'6" overall length and 18'8" nave width.

## Stages

1. Massing: footprint-locked volumes/roof forms per Section 7 dimensions.
2. Openings/features: doors/windows and identity features named in evidence.
3. Materials/refinement: palette, trim/bands, chimneys/crosses. Candidate = stage 3.

## Palette / heights

White novelty siding, dark shingle roofs. Nave eave 3.5 m, ridge 6.0 m; cupola top 7.6 m + cross.

## Gaps

- Nave window count: photo shows four tall windows on south wall; text silent.
- Altar east end shakes vs siding not distinguished in model.

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 4.1 (massing/openings/features/materials/footprint 4.5/3.5/4.0/4.0/4.5), footprintProblem `none`.
