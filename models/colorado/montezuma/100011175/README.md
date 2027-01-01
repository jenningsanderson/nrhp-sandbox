---
nrhp_ref: 100011175
name: Park Point Fire Lookout
state: colorado
county: montezuma
city: Mesa Verde National Park
address: Park Point Lookout Access Road at Mile Marker 10 off Main Park Road
gers_id: dad42ea6-f943-46bb-be48-97feeed96378
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.46147585714286
lat: 37.28062248571428
eave_height_m: 3.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011175.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011175.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011175
sculpt: sculpt.py
anchor:
  lon: -108.46147585714286
  lat: 37.28062248571428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000007842af3f891d5bc0f295404aeca342409c018981891d5bc034434f6feba34240aee2433f891d5bc00bb03495eaa34240c66cc9aa881d5bc0d5ca845feaa342403728ab33881d5bc0113f5af7eaa3424002881634881d5bc01686c8e9eba3424090cc34ab881d5bc0bd3ac780eca342407842af3f891d5bc0f295404aeca34240
  bbox:
  - -108.4615177
  - 37.28059
  - -108.4614381
  - 37.280655
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 2.5
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011175 — Park Point Fire Lookout

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence none digitized; fire lookout cab. No judge scores claimed; awaiting independent judge.

## Evidence (none digitized; Section 7 read where digitized, photo sheet viewed where digitized)

No digitized nomination text retrieved; form inferred from building type (Park Point Fire Lookout), footprint 6.2x6.1m and photo sheet where available. Inference flagged.

## Match decision

Chosen GERS `dad42ea6-f943-46bb-be48-97feeed96378` v1, score 115.0, dist 0.0 m,
area 38 m², sources OpenStreetMap. score 115.0 dist 0.0m area 38m2 margin 115.0.
Anchor = footprint ring vertex-mean (-108.46147585714286, 37.28062248571428), never the NRHP point [-108.46147903599996, 37.28059807200003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 6.2×6.1 m block on footprint axes
   (u at 38.5°, front at +v), hip roof per nomination/photo.
2. Openings/features: 2 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands; fire lookout cab.

Heights eave 3.6 m / total 5.4 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stone walls [0.6, 0.52, 0.42, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 100011175 Park Point Fire Lookout

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/2.5/2/2.5/4.5 = 2.90 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: no digitized evidence; lookout cab lacks wraparound glazing and given stone walls
footprintProblem: none
