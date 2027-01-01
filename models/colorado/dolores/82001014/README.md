---
nrhp_ref: '82001014'
name: Kauffman, William, House
state: colorado
county: dolores
city: Rico
address: Silver St.
gers_id: b6f7eb82-8e25-49bd-b452-b6bbf2753c92
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.0297285
lat: 37.6931085
eave_height_m: 6.8
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001014.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001014.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001014
sculpt: sculpt.py
anchor:
  lon: -108.0297285
  lat: 37.6931085
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009677d503e6015bc00729780ab9d842409529e620e8015bc00729780ab9d842409529e620e8015bc05beb8b84b6d842409677d503e6015bc05beb8b84b6d842409677d503e6015bc00729780ab9d84240
  bbox:
  - -108.029793
  - 37.69307
  - -108.029664
  - 37.693147
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001014 — Kauffman, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence

Two-story brick residence 1891-92, 25x35ft long axis nearly east-west; flat roof pitched ~2in/12 front-to-back; wood cornice east(front)/south, surviving east; recessed brick panels containing bays; east facade arched entrance with transom + large window first level, two segmentally arched bays second; south central entrance + large window, three arched bays above; north two bays one per floor; porch west/south originally, now gone (not modelled).

## Match decision

Chosen GERS `b6f7eb82-8e25-49bd-b452-b6bbf2753c92` v1, score 39.2, dist 0.8 m,
area 97.3 m², sources OpenStreetMap. score39.2 dist0.8m area97m2, 11.4x8.5m vs text 10.7x7.6m; margin14.2 over named hotel 188m away.
Anchor = footprint ring vertex-mean (-108.0297285, 37.6931085), never the NRHP point
(-108.02980224999999, 37.69314718600003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.7×7.6 m block on footprint axes (u at 0°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 6.8 m / total 7.3 m from nomination form and photo proportion.
Wall [0.58, 0.28, 0.2, 1] roof [0.3, 0.28, 0.27, 1] accent [0.88, 0.84, 0.76, 1] texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 82001014 Kauffman, William, House (dolores, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3.5/2.5/2/3.5/4 = 3.10
Verdict: HELD
Largest discrepancy: Documented recessed brick panels, segmental-arched bay rhythm (east 2+entry, south 3 above) and cornice are barely present; render shows a near-blank flat-roof box with very few openings.
footprintProblem: none

Massing/flat roof and footprint (11.4x8.5 vs 10.7x7.6m text) good; brick palette correct. Fix openings on all elevations and cornice/panel articulation.
