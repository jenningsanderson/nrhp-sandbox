---
nrhp_ref: '78000993'
name: Grice Inn
state: georgia
county: johnson
city: Wrightsville
address: E. Elm St.
gers_id: d6167081-907e-4665-9798-a96a2a1dd0b8
overture_version: 2
status: finished
held_reason: null
lon: -82.7162402
lat: 32.72970139
eave_height_m: 6.9
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000993.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000993.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000993
sculpt: sculpt.py
anchor:
  lon: -82.7162402
  lat: 32.72970139
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003f4fa84cd6ad54c0e325ee67675d4040c8ed974fd6ad54c0531d177a695d40401ab50c82d8ad54c083a1b371695d404091161d7fd8ad54c00d778945675d40401ba19fa9d7ad54c06075e448675d4040d3c32ba4d7ad54c01b796a3f635d4040286f360cd5ad54c080b4a448635d40406f4caa11d5ad54c060a3f66c675d40403f4fa84cd6ad54c0e325ee67675d4040
  bbox:
  - -82.7163396
  - 32.7295913
  - -82.7161284
  - 32.7297814
publishable: true
footprint_problem: none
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
  sculptor_agent: fe2303c2-e522-4ce7-9a6d-01b1a276a40a
  judge_agent: f566b2a0-7fb2-4759-91ef-fd833796fd4a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000993 — Grice Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge. No final scores claimed.

## Evidence (NPS Text+Photos PDFs viewed (south/east corner exterior))

1905 Grice Inn, two-story four-over-four central-hall, brick stretcher-bond lower level with segmental arches, clapboard upper level, double porch with lattice balustrade wrapping south (Elm) and east (State) sides, shed porch roofs on chamfered posts (lower posts on low brick wall), gable-resting-on-hip roof, two interior chimneys at apex, 9/9 windows, central door flanked by two windows each level front, State St elevation same without upper door, two-room rear (north) addition two years later across back porch/dogtrot with central chimney. Photos viewed: south+east facades corner view.

## Match decision

Chosen GERS `d6167081-907e-4665-9798-a96a2a1dd0b8` v2, score 37.4, dist 2.6 m,
area 296.4 m², sources OpenStreetMap, Microsoft ML Buildings.
score 37.4, nearest 2.6m, area 296.4m2, margin 26.9; stepped footprint = main block (U-4.4..10.5,V-12.2..1.9) + north addition (U-9.3..3.3,V1.4..8.8), fits Elm/State corner description.
Anchor = footprint ring vertex-mean (-82.71624020, 32.72970139), never the NRHP point
(-82.71636713199996, 32.72972713100006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dome, signs as documented;
   lettering not modelled.

Two-story inn: brick lower band, clapboard upper, gable-on-hip roof with two apex chimneys, double lattice-railed porch wrapping south+east, north rear addition. Lattice approximated by rail balusters, flagged.

Heights eave 6.9 m / total 9.8 m from nomination stories/form
and photo proportion; Overture height 4.01840877532959 checked. Palette wall
[0.8, 0.74, 0.64, 1], roof [0.34, 0.32, 0.3, 1], accent [0.3, 0.22, 0.18, 1], texture clapboard.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used.

## Stage 5 fix (f-ga4, addressing judge largest discrepancy)

Reduced double-porch projection from 2.2 m to 1.6 m, added dense lattice balustrade uprights south+east, and raised rear addition eave/ridge so it no longer reads one-story/low.
Regression check vs stage-3: regular window/bay rhythm retained, no complexity added without nomination/photo evidence; identity/footprint flags in JUDGE.md unchanged where geometry cannot resolve them.

## Judge reviews

# Judge review — georgia/johnson/78000993

Independent judge agent: j-ga4 (session f566b2a0-7fb2-4759-91ef-fd833796fd4a), separate from sculptor. LOCAL ONLY.
Method: read nomination Section 7/description and south/east corner exterior photo viewed from cache-ga4, rendered candidate.gltf with pipeline/render_gltf_png.py, compared render vs evidence. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.

Scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: double porch extends ~2.2 m beyond the stepped footprint and lattice balustrade is approximated by rail balusters; rear addition reads one-story/low
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Evidence: Section 7 + south/east facades photo. Two-story four-over-four block, brick lower level / clapboard upper, gable-resting-on-hip roof with two apex chimneys, double porch wrapping south+east on chamfered posts over low brick wall, central door flanked by two windows, and north rear addition all match. Score 37.4, nearest 2.6 m, 296.4 m2 stepped footprint fits Elm/State corner. Regression/detail: 9/9 window rhythm regular; lattice detail simplified, no spurious features.

## Re-judge (rj-ga4, separate agent, LOCAL ONLY)

Independent re-judge agent: rj-ga4 (session 734c0290-4534-4f0a-93ec-2e0e5a14a9b7), separate from sculptor, stage-4 judge and stage-5 fixer. Method: re-read nomination Section 7/description from cache-ga4 and viewed exterior photos where digitized (text-only labelled where Photos PDF is a placeholder), rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) with pipeline/render_gltf_png.py and compared vs evidence and stage 3; materials judged from sculpt palette/spec as wall texture renders beige in that renderer. No sculpt.py edits.

Final scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: double porch still projects beyond the stepped footprint and lattice balustrade is approximated by dense uprights rather than true lattice
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Two-story four-over-four block, brick lower/clapboard upper, gable-on-hip roof with two apex chimneys, double porch wrapping south+east on posts over low brick wall, and raised rear addition match Section 7 and south/east photo; stage-5 lattice uprights and rear-addition height improve stage 3. Regression/detail: 9/9 window rhythm regular, no spurious features.
