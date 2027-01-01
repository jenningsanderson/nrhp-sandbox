---
nrhp_ref: 85001059
name: Wildhack's Grocery Store-Post Office
state: colorado
county: summit
city: Frisco
address: 510 Main St.
gers_id: 25e8064c-8c16-4333-8184-890750cf9ced
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.09572595
lat: 39.575948175
eave_height_m: 6.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001059.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001059.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001059
sculpt: sculpt.py
anchor:
  lon: -106.09572595
  lat: 39.575948175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f06dfab31f865ac0d03d9061bac943406c2ae67b21865ac07754ebb3b9c9434084e27d0b21865ac0d8f2caf5b6c94340082692431f865ac09c1c99a2b7c94340f06dfab31f865ac0d03d9061bac94340
  bbox:
  - -106.0957937
  - 39.575896
  - -106.0956582
  - 39.5760004
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001059 — Wildhack's Grocery Store-Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; assumptive nearest, footprint partial. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

One-story frame vernacular store/post office with 2.5-story frame addition, original 14x14ft cabin encased, 1.5-story west wing fish-scale gable shingles, false front one-story section, 1920s east 2.5-story addition front flush double door transom sidelight windows two second windows single gable window, metal sheathing walls/roofs, two chimneys. Photo 1 viewed: tall gabled addition left double door/two upper/gable window, lower false-front/metal-roof store right stone chimney.

## Match decision

Chosen GERS `25e8064c-8c16-4333-8184-890750cf9ced` v4, score 14.4, dist 25.6 m,
area 92 m², sources Microsoft ML Buildings. score14.4 dist25.6m nearest, footprint 92m2 9.6x9.5m; assumptive nearest flagged, footprint likely only part of complex (photo wider), identity held.
Anchor = footprint ring vertex-mean (-106.09572595, 39.575948175), never the NRHP point
(-106.09536675099997, 39.575965921000034).

## Model / stages / palette / heights

1 tall 2.5-story gable addition + lower false-front store within footprint; 2 double door/sidelights upper/gable windows store windows/door; 3 chimneys false-front parapet. Palette weathered metal/frame white trim.

Heights eave 6.4 m / total 8.8 m: Tall addition eave 6.4/total 8.8m, store 3.4m; Overture 2.89m store eave only.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 85001059 Wildhack's Grocery Store-Post Office (summit, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3.5/3/3/3/2 = 2.90
Verdict: HELD
Largest discrepancy: Tall 2.5-story addition front matches photo, but lower false-front store/post office wing is compressed into a small side block; footprint is only part of wider complex.
footprintProblem: too-small

Assumptive nearest 25.6m, square 92m2 footprint partial. Weathered metal/frame palette plausible.
