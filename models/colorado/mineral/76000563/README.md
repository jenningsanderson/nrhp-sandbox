---
nrhp_ref: '76000563'
name: Wagon Wheel Gap Railroad Station
state: colorado
county: mineral
city: Creede
address: SE of Creede at Wagon Wheel Gap off CO 149
gers_id: 712c4dde-4542-4917-8c39-1f6ff42ac73e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.826170175
lat: 37.7654009875
eave_height_m: 4.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000563.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000563.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000563
sculpt: sculpt.py
anchor:
  lon: -106.826170175
  lat: 37.7654009875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000abe39de8dfb45ac0274ae768fae14240bcbb84f9e1b45ac062348694fae142403f6c8e18e2b45ac09f443af2f6e14240cf746506e0b45ac0cf9ac4c5f6e14240f3d71a00e0b45ac0757dd580f7e14240e81b2cf7ddb45ac03a933655f7e142405f6633e2ddb45ac0869ad7c7f9e14240c94164ecdfb45ac0c28476f3f9e14240abe39de8dfb45ac0274ae768fae14240
  bbox:
  - -106.8262998
  - 37.7653434
  - -106.8260427
  - 37.7654596
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000563 — Wagon Wheel Gap Railroad Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; assumptive match, cross-gable/shed roof simplified. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence

Basically rectangular with rectangular trackside dispatcher's bay and slightly indented freight wing; bracket-supported slightly bellcast shed roofs pierced front/back by off-center gable roofs signifying 26x37ft passenger section; single-stack chimney with string course near crux; 50x72ft single-floor freight wing juts at level above passenger floor; clapboard over plain vertical wainscoting; shingled gable pediments radiating ornament; yellow paint chocolate-brown trim (photo 1 viewed: cross-gable depot, bay, freight wing).

## Match decision

Chosen GERS `712c4dde-4542-4917-8c39-1f6ff42ac73e` v2, score 15.6, dist 24.4 m,
area 228.4 m², sources OpenStreetMap, Microsoft ML Buildings. only candidate within range, score15.6 dist24.4m area228m2 12.3x22.1m fits passenger+freight plan; assumptive <=25m flagged.
Anchor = footprint ring vertex-mean (-106.826170175, 37.7654009875), never the NRHP point
(-106.82627314999996, 37.765127766000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.0×11.5 m block on footprint axes (u at 90°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 4.2 m / total 7.0 m from nomination form and photo proportion.
Wall [0.85, 0.72, 0.45, 1] roof [0.38, 0.28, 0.2, 1] accent [0.42, 0.28, 0.18, 1] texture wood.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 76000563 Wagon Wheel Gap Railroad Station (mineral, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 2/2/2/3.5/3 = 2.50
Verdict: HELD
Largest discrepancy: Off-center cross gables, trackside dispatcher's bay, bracketed bellcast shed roofs and shingled pediments in photo are garbled/absent; roof massing reads as overlapping slabs.
footprintProblem: none

Assumptive match (only candidate, 24.4m) but plan size fits passenger+freight; footprint 3. Yellow/chocolate palette correct. Fix cross-gable/bay/freight-wing articulation.
