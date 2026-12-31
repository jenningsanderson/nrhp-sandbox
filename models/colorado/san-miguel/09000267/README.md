---
nrhp_ref: 09000267
name: Lewis Mill
state: colorado
county: san-miguel
city: Telluride
address: 3.5 mi. SE of Telluride at the head of Bridal Veil Basin
gers_id: 5dcb4679-8126-4cb9-936e-b733bbeea306
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.77511529166667
lat: 37.87896405833333
eave_height_m: 11.0
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000267.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000267.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000267
sculpt: sculpt.py
anchor:
  lon: -107.77511529166667
  lat: 37.87896405833333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000feb4f6e39bf15ac0226bb2eb83f04240ce2dbeb29cf15ac06374e55883f0424086f425659cf15ac0c9e369f981f04240affa6d999df15ac0e211cb1c81f04240a46659419df15ac03c7771d17ff04240ab2c65749bf15ac07da87eef80f04240a5b448249bf15ac0b9228cfa7ff042405d92b9e89af15ac0c52c6ae67ff04240d5aeaeaf9af15ac0dd5acb097ff042404d8f5ced97f15ac053b3075a81f0424040ad58b299f15ac0cda89e7186f04240c26b97369cf15ac0b66c08e984f04240feb4f6e39bf15ac0226bb2eb83f04240
  bbox:
  - -107.7752441
  - 37.8788769
  - -107.7748979
  - 37.8791029
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000267 — Lewis Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; stepped mill simplified, decay not modelled. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence

Five-story timber-frame mill on slope, central front-gabled section intersected by two stepped shed-roof portions; wood sheathing corrugated galvanized iron siding/roof, exposed rafter tails, metal flue east shed, timber crib walls/sills stone leveling, braced floor beam tails; west facade central gable two stories, door missing, window + double gable window, upper shed three stories paired windows each story, lower shed 3.5 stories; originally white 6/6 double-hung, much siding/glazing lost (modelled intact form).

## Match decision

Chosen GERS `5dcb4679-8126-4cb9-936e-b733bbeea306` v1, score 59.0, dist 6.0 m,
area 406.9 m², sources OpenStreetMap. score59 dist6.0m area407m2 name-sim1.00 Lewis Mill only candidate, irregular 21.6x27.5m.
Anchor = footprint ring vertex-mean (-107.77511529166667, 37.87896405833333), never the NRHP point
(-107.77508731399996, 37.87882573600007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.0×16.0 m block on footprint axes (u at 119°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 11.0 m / total 15.5 m from nomination form and photo proportion.
Wall [0.52, 0.48, 0.44, 1] roof [0.46, 0.44, 0.42, 1] accent [0.88, 0.86, 0.8, 1] texture metal.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 09000267 Lewis Mill (san-miguel, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3/3/2.5/3/3.5 = 3.00
Verdict: HELD
Largest discrepancy: Five-story stepped shed/gable mill is approximated but central front-gabled section, paired windows per story and timber/crib detail are simplified; front elevation is largely blank in render.
footprintProblem: none

NPS photo p1 is landscape/context only; judged vs Section 7. Footprint named Lewis Mill, irregular. Corrugated metal palette plausible, decay not modelled.
