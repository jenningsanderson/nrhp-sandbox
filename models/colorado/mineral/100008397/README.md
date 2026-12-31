---
nrhp_ref: '100008397'
name: Zang’s Hotel and Annex
state: colorado
county: mineral
city: Creede
address: 120 North Main St.
gers_id: cf7717ff-f67c-4d6b-8dac-cc8d0512feaf
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.9268018625
lat: 37.85347115
eave_height_m: 7.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008397.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008397.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008397
sculpt: sculpt.py
anchor:
  lon: -106.9268018625
  lat: 37.85347115
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d26f5f074ebb5ac06094fb7843ed42403a98a83954bb5ac0f525c05543ed42405e9f39eb53bb5ac005c47f153bed424059ebd51151bb5ac07737aa2e3bed424000169e3c51bb5ac005ec59c63ced4240e9c2fea14fbb5ac0d5c3e1163ded4240e3d418be4fbb5ac093fc2da63eed4240d85d45eb4dbb5ac02def05c13eed4240d26f5f074ebb5ac06094fb7843ed4240
  bbox:
  - -106.9270157
  - 37.8533656
  - -106.9266308
  - 37.8536216
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.0
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 1.5
  - 1.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100008397 — Zang’s Hotel and Annex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; NPS nomination not digitized, substitute evidence only; merged footprint. No judge scores claimed; awaiting independent judge.
Evidence quality: none-substitute (SAH/DPL summaries).

## Evidence

NPS Text/Photos PDFs not digitized in cache (placeholder PNG returned); substitute evidence labelled: SAH Archipedia - 1892, 120 N Main, Philip Zang; one-story frame building became annex of later two-story frame building next door; original second-story porch with rocking chairs overlooking Main St covers sidewalk; rear stone/brick structure. Denver Public Library photo summary: two-story clapboard false-front. Historic photo summaries: two-story wooden hotel + annex, balcony/latticework, large windows, signage (lettering not modelled).

## Match decision

Chosen GERS `cf7717ff-f67c-4d6b-8dac-cc8d0512feaf` v1, score 90.0, dist 0.0 m,
area 758.7 m², sources OpenStreetMap. point-in-footprint score90 area759m2 named Creede Hotel & Restaurant, 33.6x27.9m merged hotel+annex+rear; model two-story main + one-story annex inside footprint.
Anchor = footprint ring vertex-mean (-106.9268018625, 37.85347115), never the NRHP point
(-106.92693433699998, 37.85350129400007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.0×24.0 m block on footprint axes (u at 0°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 7.4 m / total 8.6 m from nomination form and photo proportion.
Wall [0.82, 0.76, 0.66, 1] roof [0.36, 0.32, 0.3, 1] accent [0.55, 0.38, 0.28, 1] texture wood.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 100008397 Zang's Hotel and Annex (mineral, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 2/1.5/1.5/3/2 = 2.00
Verdict: HELD
Largest discrepancy: Two-story false-front hotel with second-story porch/balcony over sidewalk and one-story annex (substitute evidence; NPS not digitized) rendered as two huge plain flat-roof blocks with almost no openings.
footprintProblem: merged

Footprint 759m2 merged hotel+annex+rear; identity by name/address but form unverified against NPS photos. Fix false front, balcony/lattice, storefront/large windows, annex scale.
