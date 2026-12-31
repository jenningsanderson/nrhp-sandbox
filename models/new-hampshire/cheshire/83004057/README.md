---
nrhp_ref: 83004057
name: Mountain View Farm
state: new-hampshire
county: cheshire
city: Dublin
address: Upper Jaffrey Rd.
gers_id: b3648204-d250-43db-932b-b64e49013ca5
overture_version: 4
status: finished
lon: -72.0674924
lat: 42.8890971
eave_height_m: 6.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004057.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004057.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004057
sculpt: sculpt.py
anchor:
  lon: -72.0674924
  lat: 42.8890971
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000004d96a47c520452c06116da39cd71454088523184520452c069df81a6ca714540609ad8324f0452c04b6ab290ca714540dd00d8254f0452c0c046edd9ce7145401810b5c8510452c0f5fd8aebce7145403b736ac2510452c012f758fad0714540523937b7530452c05ff0c407d1714540ab538ac2530452c032923d42cd7145404d96a47c520452c06116da39cd714540
  bbox:
  - -72.0676123
  - 42.8889943
  - -72.0673308
  - 42.8891916
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004057 — Mountain View Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `rounds/stage-5.gltf` (= candidate, stage-5 fix).
Status held, assumptive identity (identity_held) as below; awaiting independent judge. No judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

Substantial 2.5-story frame clapboarded house in two sections: 1903 Georgian Revival main block, 6-bay, heavy dentiled cornice, columned porch across front, dormers, 6/1 windows, Palladian windows in gable ends and central dormer; set-back wing is original late-18th-c. farmhouse, updated 2/2 windows. Photo 1 viewed: white facade, black shutters, full-width columned porch, three dormers (central wide Palladian-like), dark shingle gable roof.

## Match decision

Chosen b3648204 v4 score13.0 dist27.0m area338.7m2; next candidate 262m away. 25-50m band but convergence: only building near point and large stepped footprint (23.0x21.8m bbox) fits two-section main-block-plus-set-back-wing plan. Assumptive identity_held.
Anchor = footprint ring vertex-mean (-72.0674924, 42.8890971), never the NRHP point [-72.06699581999999, 42.88911465700005].

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/ell/wing volumes and roof forms per nomination/photo.
2. Openings/features: bay rhythm, doors, windows, dormers per text/photo; unseen elevations follow documented rhythm.
3. Refinement: chimneys, bands/cornices, porch columns/deck, shutters/steps as documented.

Eave 6.2m/total 9.2m main block (wing 5.6/8.4m, porch roof 3.35-3.95m) from 2.5-story form + photo. Palette in sculpt.py WALL/ROOF/ACCENT/TEXTURE from text/photo.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge: porch/shutters/chimneys under-modelled): paired porch columns with dark screen panels + white rails (door bay open), black shutters added to ground front, Palladian gable arched centre + narrow flanks, chimneys dark masonry (roof mat) not white.

## Judge reviews

# Judge review — 83004057 Mountain View Farm
Judge agent: f7013783-a33a-4a7a-a595-ef115fcd7635 (separate judge)
Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Full-front columned/screened porch and black shutters are under-modelled (open shed porch, white chimneys); add screening/paired columns, shutters and brick chimneys.
footprintProblem: unsure-match
Text/photo: 2.5-story Georgian Revival 6-bay main block, dentiled cornice, columned front porch, 3 dormers with central Palladian, set-back original farmhouse wing. Model captures two-section massing, 3 dormers/central wide dormer, cornice band and porch extent. Porch screening/paired columns, black shutters and Palladian detail are missing or generic; chimneys white. Stepped 338.7m2 footprint at 27.0m is plausible convergence, still assumptive.

## Re-judge after stage 5
Re-judge scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: Screen panels read near-black/opaque rather than pale screening and identity is assumptive at 27.0m; lighten screens and verify match.
footprintProblem: unsure-match
Improvement vs prior 3.20: paired porch columns with screening and open door bay, black shutters, Palladian gable arched centre/flanks, and dark masonry chimneys address the stage-3 gaps.
No material regression: 6-bay rhythm and three dormers remain regular; central dormer Palladian glazing is still generic.
