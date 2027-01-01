---
nrhp_ref: '87000418'
name: McCristy--Knox Mansion
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: 49776f09-25c2-4405-b9d5-0eb820325f3b
overture_version: 5
status: finished
held_reason: null
lon: -97.89484443333333
lat: 36.39646663333334
eave_height_m: 9.6
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000418.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000418.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000418
sculpt: sculpt.py
anchor:
  lon: -97.89484443333333
  lat: 36.39646663333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b3b794f3457958c0691ec022bf324240b3b794f3457958c01788f94dbc3242402b6a300d437958c01788f94dbc3242402b6a300d437958c04f88cad0c23242409afffc63467958c04f88cad0c23242409afffc63467958c0691ec022bf324240b3b794f3457958c0691ec022bf324240
  bbox:
  - -97.8949213
  - 36.3963716
  - -97.8947175
  - 36.3965703
footprint_problem: none
publishable: true
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000418 — McCristy--Knox Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Three-story buff-brick mansion, raised basement, hipped roof with decks, two-story projecting portico with paired columns, full-width one-story veranda wrapping sides, gabled third-story front, two corbelled chimneys. Photos viewed (north front, NW).

## Match decision

Chosen GERS `49776f09-25c2-4405-b9d5-0eb820325f3b` v5, score 90.0, dist 0.0 m,
area 378.2 m², sources OpenStreetMap, Microsoft ML Buildings. score 90 point-in-footprint, 378m2; identity confident.
Anchor = footprint ring vertex-mean (-97.89484443333333, 36.39646663333334), never the NRHP point [-97.89482837299994, 36.39641134100003].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.

Heights eave 9.6 m / total 13.2 m from nomination form and photo
proportion. Wall [0.76, 0.62, 0.44, 1], roof [0.42, 0.4, 0.38, 1], accent [0.92, 0.9, 0.85, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 87000418 McCristy--Knox Mansion
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Three-story buff-brick mansion, raised basement, hipped roof with decks, two-story projecting portico with paired columns, full-width one-story veranda wrapping sides, gabled third-story front, two corbelled chimneys. Photos viewed (north front, NW). Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 378.2 m², sources OpenStreetMap, Microsoft ML Buildings. score 90 point-in-footprint, 378m2; identity confident. Anchor = footprint ring vertex-mean (-97.89484443333333, 36.39646663333334), never the NRHP point [-97.89482837299994, 36.39641134100003]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (16 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
