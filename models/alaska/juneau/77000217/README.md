---
nrhp_ref: '77000217'
name: Bergmann Hotel
state: alaska
county: Juneau
city: Juneau
address: 434 3rd St.
gers_id: 723ae7ce-9be7-413d-abd9-9df7a3f54f94
status: finished
held_reason: null
lon: -134.409599
lat: 58.302653
eave_height_m: 9.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000217.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000217.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000217
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 3.5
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
  lon: -134.409599
  lat: 58.302653
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000074ce4f711ccd60c006f52d73ba264d4086c613411ccd60c0bf4868cbb9264d407c2766bd18cd60c0b0fecf61be264d40705f07ce19cd60c038328ffcc1264d405da626c11bcd60c0bc783f6ebf264d409301a08a1bcd60c0d4d4b2b5be264d40682096cd1ccd60c022a64412bd264d402d95b7231ccd60c0cac2d7d7ba264d4074ce4f711ccd60c006f52d73ba264d40
  bbox:
  - -134.409766
  - 58.302545
  - -134.40927
  - 58.302795
publishable: true
---

# 77000217 - Bergmann Hotel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 4.0/3.5/3.0/3.5/4.0), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- "Rectangular, three-storied, shingled, with 66 windows and full basement"
- "shingled facade has always been the most impressive architectural feature... noteable for lack of embellishment"
- Photo p.1: three-story shingled block, regular window grid, flat roof, hillside.

## Match decision

Chosen 723ae7ce nearest at 0.2m (score 39.8, margin 16.4), 362m2; footprintProblem=none. Note same footprint was a rejected candidate for St. Nicholas/Davis.
footprintProblem: `none` (provisional, sculptor assessment).

## Stages

1. Massing: three-story rectangular block, flat parapet roof.
2. Openings: 8-bay front grid x3 floors (66-window rhythm), back/end windows, entry.
3. Materials/refinement: basement/cornice bands, entry canopy/steps, chimney.

## Palette / heights

Weathered shingle brown-gray, dark flat roof. Eave 9.6m, parapet 10.4m.

## Gaps

- Window total approximated to documented 66 rhythm; demolished dining wing excluded.

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 4.0/3.5/3.0/3.5/4.0), footprintProblem `none`.
