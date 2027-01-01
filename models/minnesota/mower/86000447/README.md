---
nrhp_ref: '86000447'
name: LeRoy Public Library
state: minnesota
county: mower
city: LeRoy
address: Luella St. and Broadway
gers_id: e6b8b5a4-43b2-4a1d-9964-9f43ea4d5947
overture_version: 4
status: finished
held_reason: null
lon: -92.50389124
lat: 43.511261790000006
eave_height_m: 4.9
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000447.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000447.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000447
sculpt: sculpt.py
anchor:
  lon: -92.50389124
  lat: 43.511261790000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000001b98816f3f2057c0b933b85274c14540d3f9f02c412057c02474e15174c145403e3a1a2c412057c0a26deb5d72c1454003dd4da6402057c0372dc25e72c145400ffe34a4402057c04b7c49be6dc14540e0c4eb553f2057c075fbf6bf6dc14540aa2457563f2057c0981359106fc14540a598cd2d3e2057c0c19206126fc1454004b80f2f3e2057c0d20b2da171c14540bc783f6e3f2057c03d4c56a071c145401b98816f3f2057c0b933b85274c14540
  bbox:
  - -92.503978
  - 43.5111616
  - -92.5037951
  - 43.5113624
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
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

# 86000447 — LeRoy Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1915 Classical Revival library, 1.5 stories incl raised basement, rough red-brown-orange brick red grout, limestone trim, white wood portico: symmetrical front, pedimented projecting gable dentilled frieze, two smooth limestone Tuscan columns, oak bevelled-glass door, limestone PUBLIC LIBRARY header, crossed-muntin transom, triple 1/1 windows each side, basement windows, hipped roof. Photo viewed.

## Match decision

Point-in-footprint score90 dist0 area206m2, margin67.6. Outline includes portico/steps; identity confident.
Chosen GERS `e6b8b5a4-43b2-4a1d-9964-9f43ea4d5947` v4, score 90.0, dist 0.0 m, area 206.3 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-92.50389124, 43.511261790000006), never the NRHP point [-92.50383481099999, 43.51126207100003].
Frame 14.72×22.19 m at 180.15°, front at +v, centre offset (-0.38, -0.03).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) per nomination form/roof (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/cornices, porch/tower/chimneys/signage bands as documented (Stage 3); lettering not modelled.

Heights eave 4.9 m / total 7.4 m from nomination dimensions/storeys and photo proportion.
Palette wall [0.52, 0.32, 0.24, 1], roof [0.25, 0.24, 0.23, 1], accent [0.92, 0.9, 0.84, 1], texture brick.
Gaps/inference flagged in Match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 86000447 LeRoy Public Library

Scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: model fills the full deep footprint so the hipped roof dominates; building reads deeper/lower than the photo's compact library block
footprintProblem: none

Independent judge (mn18j, not the sculptor): nomination Section 7 text and Photos PDF from cache-mn18 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the building README match record. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Photo/text: 1.5-story red-brown brick Classical Revival library, raised basement, limestone trim, white portico with pedimented gable and two Tuscan columns, triple windows each side, basement windows, hipped roof. Model has all identity features, correct red brick/white trim, steps and header band. Depth/roof mass is heavy and basement windows are over-regularised under every triple window.

Regression/detail check: Windows regular triple rhythm as documented; silhouette portico pediment and hip roof correct, columns are columns. No spurious dormers/chimneys.
