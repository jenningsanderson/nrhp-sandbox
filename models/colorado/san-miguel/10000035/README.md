---
nrhp_ref: '10000035'
name: Valley View Leasing and Mining Company Mill
state: colorado
county: san-miguel
city: Ophir
address: CO 145, 2.8 mi. S. of Ophir
gers_id: 0fa39977-1b9f-4115-9f18-c3d5f1d7e6ca
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.8845815
lat: 37.849190325
eave_height_m: 12.0
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000035.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000035.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000035
sculpt: sculpt.py
anchor:
  lon: -107.8845815
  lat: 37.849190325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001d3636e098f85ac07bb482f0b2ec42404912842ba0f85ac04a247612b6ec42400d987620a1f85ac01c3cb8e0b1ec42401745b4c299f85ac0e2d3522faeec42401d3636e098f85ac07bb482f0b2ec4240
  bbox:
  - -107.8848344
  - 37.8490657
  - -107.8843308
  - 37.8493064
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000035 — Valley View Leasing and Mining Company Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; text-only (photos placeholder), stepped height simplified. No judge scores claimed; awaiting independent judge.
Evidence quality: text-only.

## Evidence

Matterhorn Mill approx 146ft E-W x 46ft N-S, highest east 96ft (terrain-relative; model height from levels not 96ft absolute), stepped downslope foundation levels; wooden frame approx 1:2 pitch gabled head house four-story east end full story above 1:2 shed section downslope, ridge parallel east elevation, corrugated iron roofs fascias, tiered corrugated/vertical board cladding, tall metal flue NW boiler, concrete foundations 1961-2, 6/6 double-hung plain trim, south conveyor shed addition, east loading doors. Photos PDF placeholder; text only.

## Match decision

Chosen GERS `0fa39977-1b9f-4115-9f18-c3d5f1d7e6ca` v2, score 29.0, dist 11.0 m,
area 654.5 m², sources OpenStreetMap, Microsoft ML Buildings. score29 dist11.0m area654m2 named Matterhorn Mill (other name in nomination) 41.4x16.7m vs text 44.5x14m; assumptive <=25m.
Anchor = footprint ring vertex-mean (-107.8845815, 37.849190325), never the NRHP point
(-107.88437233899998, 37.84896746000004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 42.0×15.0 m block on footprint axes (u at -17°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 12.0 m / total 16.0 m from nomination form and photo proportion.
Wall [0.54, 0.5, 0.46, 1] roof [0.48, 0.46, 0.44, 1] accent [0.86, 0.84, 0.78, 1] texture metal.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 10000035 Valley View Leasing and Mining Company Mill (san-miguel, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3.5/3/3/3/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Text-only (photos placeholder): gabled head house, shed section, flue and window rows present, but stepped downslope levels, conveyor shed and loading doors are simplified.
footprintProblem: none

Footprint named Matterhorn Mill, size close to 146x46ft text, assumptive. Corrugated/vertical board palette plausible.
