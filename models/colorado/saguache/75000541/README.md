---
nrhp_ref: '75000541'
name: Saguache School and Jail Buildings
state: colorado
county: saguache
city: Saguache
address: U.S. 285 and San Juan Ave.
gers_id: 8096ddcd-bdc2-460e-ac5f-ff2065664b0a
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.14454375000001
lat: 38.08785373333333
eave_height_m: 3.8
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000541.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000541.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000541
sculpt: sculpt.py
anchor:
  lon: -106.14454375000001
  lat: 38.08785373333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000920dff4440895ac0517d31a53f0b434097546d3741895ac0a47b8ca83f0b43404a720a3c41895ac0e71a66683c0b4340d45ee9213f895ac0ac5ed9603c0b43408c81751c3f895ac015a7ff51400b434032eebc4340895ac0fd643156400b4340920dff4440895ac0517d31a53f0b4340
  bbox:
  - -106.1446066
  - 38.0877801
  - -106.144477
  - 38.0879009
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000541 — Saguache School and Jail Buildings

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; jail/school division approximate. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence

1874 one-story adobe school, very thick walls, gabled roof tapering both sides from wood beam, wood shingles replaced rubberoid, gray cement patches, deep-seated high windows, no extra trim; 1908 jail adjoins, steel cell block front office/women's cell iron bars, metal sheet shingle-like roof; 1972 room + entrance porch joining jail and old building. Overall measurements on enclosed sheet (not extracted).

## Match decision

Chosen GERS `8096ddcd-bdc2-460e-ac5f-ff2065664b0a` v3, score 31.5, dist 8.5 m,
area 138.3 m², sources OpenStreetMap, Microsoft ML Buildings. score31.5 dist8.5m area138m2 L-shaped 13.3x11.2m; second 115m2 NE candidate separate building rejected; assumptive <=25m, school+jail modelled as adjoining blocks in L footprint.
Anchor = footprint ring vertex-mean (-106.14454375000001, 38.08785373333333), never the NRHP point
(-106.14441288999996, 38.08772338500006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.0×13.0 m block on footprint axes (u at 90°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 3.8 m / total 5.8 m from nomination form and photo proportion.
Wall [0.72, 0.66, 0.56, 1] roof [0.42, 0.36, 0.3, 1] accent [0.88, 0.84, 0.76, 1] texture adobe.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 75000541 Saguache School and Jail Buildings (saguache, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3/2/2/3.5/3 = 2.70
Verdict: HELD
Largest discrepancy: Adobe school, adjoining jail and joining entrance porch (photo caption) are not clearly divided; roofs overshoot and deep-set high windows/bars are sparse.
footprintProblem: none

Assumptive L-shaped footprint containing both resource buildings; division approximate. Adobe palette plausible.
