---
nrhp_ref: '76000360'
name: Wickersham House
state: alaska
county: Juneau
city: Juneau
address: 213 7th St.
gers_id: c3e94ff7-fb72-4be0-a9b0-06ea0899b2f1
status: finished
held_reason: null
lon: -134.4122115
lat: 58.303171
eave_height_m: 4.3
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000360.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000360.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000360
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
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
  lon: -134.4122115
  lat: 58.303171
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002e3718ea30cd60c0b5a4a31ccc264d4082c5e1cc2fcd60c0ba2d910bce264d4011ab3fc230cd60c0c573b680d0264d40bd1c76df31cd60c0c0eac891ce264d402e3718ea30cd60c0b5a4a31ccc264d40
  bbox:
  - -134.412338
  - 58.303104
  - -134.412085
  - 58.303238
publishable: true
---

# 76000360 - Wickersham House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.7 (massing/openings/features/materials/footprint 4.0/3.5/3.5/4.0/3.5), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- "1-1/2 storys with full poured concrete basement. The high gabled roof, shingled, encloses a full-length attic, with windows at each end"
- "Exterior is shiplap siding, which... has always been painted white"
- "full-length first-floor sun-porch" on true front; back entrance off 7th Street with "center dormer gable pyramided from the first story roof slope"
- Photo p.1: white gabled house from 7th St, dormer, trees.

## Match decision

Chosen c3e94ff7 point-in-footprint score 90, 111m2; footprintProblem=none. Sun-porch extends beyond footprint (flagged in gaps).
footprintProblem: `none` (provisional, sculptor assessment).

## Stages

1. Massing: main block on basement, high gable, front sun-porch.
2. Openings: sun-porch glass, back door/windows, end windows + attic windows, centre dormer.
3. Materials/refinement: basement/cornice bands, entry steps, chimney, porch posts.

## Palette / heights

White shiplap, brown-gray shingle roof. Eave 4.3m, ridge 8.4m.

## Gaps

- Sun-porch outside footprint outline; interior book-shelving not modelled.

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.7 (massing/openings/features/materials/footprint 4.0/3.5/3.5/4.0/3.5), footprintProblem `none`.
