---
nrhp_ref: 02000429
name: Hodgeman County Courthouse
state: kansas
county: hodgeman
city: Jetmore
address: 500 Main St.
gers_id: 87c73c89-0806-4f63-8026-0ee7ed063ca4
overture_version: 2
status: finished
held_reason: null
lon: -99.89319689999999
lat: 38.08411555
eave_height_m: 13.3
total_height_m: 14.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000429.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000429.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000429
sculpt: sculpt.py
anchor:
  lon: -99.89319689999999
  lat: 38.08411555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000fb0fb3328f958c0767f06e5c70a4340ae81ad122cf958c0767f06e5c70a4340ae81ad122cf958c050d6b9b3c00a43400fb0fb3328f958c050d6b9b3c00a43400fb0fb3328f958c0767f06e5c70a4340
  bbox:
  - -99.893315
  - 38.0840058
  - -99.8930788
  - 38.0842253
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000429 — Hodgeman County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1929 3.5-story Second Renaissance Revival, gray brick + Carthage granite, 80ft N-S x 68ft E-W, 43.5ft to roofline +2-3ft parapet, green terra-cotta tile parapet coping/diamond belt, dentiled cornice, rusticated granite base, west front 3 arched entrances, 6 pilasters, HODGEMAN COUNTY bronze letters (band modelled, lettering not), elongated center windows, granite lintels/sills, raised granite porch/balustrade, NE gray-brick chimney, south recessed entrance. Photos 1,3 viewed (west/east).

## Match decision

REJECT nearest 70cd83cd (51.7m2, 7.2m square, dist3.8, score36.2): far too small for documented 80x68ft courthouse. Chosen 87c73c89 504.6m2 20.7x24.3m = 68x80ft exactly, dist17.4 score22.6, height8.3 (understates 13.3m documented). Size convergence decisive; identity confident despite score<34.
Chosen GERS `87c73c89-0806-4f63-8026-0ee7ed063ca4` v2, score 22.6, dist 17.4 m,
area 504.6 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-99.89319689999999, 38.08411555), never the NRHP point [-99.89288085499999, 38.084151449000046].

## Model / stages / palette / heights

1. Massing: footprint-rooted block U -12.13..12.13 × V -10.35..10.35 m (u at 90°), roof/tower per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands, chimneys, porch/tower/steps/signage bands as documented; lettering not modelled.

Heights eave 13.3 m / total 14.1 m from nomination/photo proportion.
Palette wall [0.62, 0.6, 0.56, 1], roof [0.24, 0.42, 0.37, 1], accent [0.18, 0.34, 0.31, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient (photo PDF placeholder noted where applicable).

## Judge reviews

# Judge — 02000429 Hodgeman County Courthouse (independent judge, stage-3 candidate)

Scores: 4/4/3/3/5 = 3.8
Verdict: PASS
Largest discrepancy: The whole inset deck roof is modelled as a solid green slab; the nomination/photos show green terra-cotta only as parapet coping and the diamond-tile belt, not as the full roof surface.
footprintProblem: none

Evidence checked: Section 7 (3.5-story gray brick/Carthage granite, 80 ft N-S x 68 ft E-W, 43.5 ft to roofline plus 2-3 ft parapet, west front, three arched entrances, six pilasters, bronze HODGEMAN COUNTY letters, elongated centre windows, dentiled cornice, rusticated granite base, raised granite porch/balustrade) and Photos 1 (west) and 3 (east, tall NE chimney); render of candidate.gltf; sculpt.py orientation (u=north, v=west, so the pilaster/porch front is correctly on the west and the chimney at the NE).

Critique: Massing and footprint are the strength — the chosen footprint is exactly the documented 68x80 ft rectangle (rejecting the 51.7 m2 nearest was correct), height and parapet read correctly, and the tall chimney matches the east photo even though it exceeds the stated total_height_m. West bay rhythm (outer bays plus elongated centre windows), three arched entrances, pilasters, lettering band (lettering itself not modelled, acceptable), porch/steps/rails and side/back window grids are all present and regular. Features/materials are weaker: dentils, diamond belt, granite lintels/sills and rustication collapse into plain bands, the trim is paler than the gray granite, and the green roof slab overstates the terra-cotta. The thin flagpole column is photo-supported.

Regression/detail check: Windows are regular with no overlapping/irregular complexity; silhouette details verified — chimney (not a spire/statue), parapet coping, no dormers or signage beyond the lettering band, correctly no tower. No complexity without evidence except the full-green deck noted above.
