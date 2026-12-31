---
nrhp_ref: '83002350'
name: Gleason, F. C. House
state: idaho
county: jerome
city: Jerome
address: 209 E. Ave. A
gers_id: db190d7b-ada0-47cb-bfa0-8908dd5f25ad
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.5159657
lat: 42.722888875
eave_height_m: 3.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002350.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002350.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002350
sculpt: sculpt.py
anchor:
  lon: -114.5159657
  lat: 42.722888875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004af8945206a15cc07b545799845c45402da006c204a15cc09ece15a5845c454080b56ad704a15cc0b9cfe0a58a5c45409d0df96706a15cc001964b998a5c45404af8945206a15cc07b545799845c4540
  bbox:
  - -114.516016
  - 42.7227966
  - -114.5159154
  - 42.7229812
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002350 — Gleason, F. C. House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1.5-story bungalow approx 31x51ft lateral wood-shingled gable roof east-west overhanging full inset porch north exposure, one-story random rubble walls, white molding separating stone from red diagonal-shingle gables, purlins with diagonal brackets, centered shed dormers both roof sides, square stone porch corner columns and piers with battered white posts, concrete stoop stone walls, south stoop metal shed roof, concrete lintels/lug sills, double/tripartite sash, carport attached east gable. Photo from northwest: inset porch, shed dormer, stone piers, red gable.

## Match decision

Top candidate 158m2/8.2x20.4m at 2.7m is north-south long and contradicts documented east-west 15.5x9.4m plan, so wrong-shape; documented size inset centred on footprint, remainder demoted to low plinth. Chosen db190d7b-ada0-47cb-bfa0-8908dd5f25ad v4 score 37.3, dist 2.7 m,
area 158.2 m2. Anchor = footprint ring vertex-mean (-114.5159657, 42.7228889),
never the NRHP point (-114.51596156999994, 42.722772484000075).
footprintProblem: wrong-shape

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 3.2 m / total 6.4 m from documented dimensions, documented wall
heights where given, and photo proportion. Wall [0.36, 0.3, 0.26, 1], roof [0.42, 0.38, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture stone; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 2/2/1/2/2 = 1.80
Verdict: HELD
Largest discrepancy: The full inset north porch with stone corner columns/piers is absent and the centred shed dormers render as narrow roof slits, with no red diagonal-shingle gables.
footprintProblem: wrong-shape

Section 7/photo: 31x51 ft bungalow, lateral east-west gable over inset porch, red gables, shed dormers both sides, tripartite sash. Model is a plain stone gable box on oversized cream plinth slabs; the 158 m2 outline is north-south long, contradicting the documented east-west plan, so footprint fit is capped.

Fix round (stage-5): full inset north porch opened (main wall recessed, side returns, low front walls, stone piers/columns, entrance gap/steps/beam), centred shed dormers both sides at eave line with paired windows, red-brown shingle gables with white molding band, tripartite sash; wrong-shape footprint cap remains, dark demoted plinth; panelized.

Final scores: 3/3/3/2/2 = 2.60
Verdict: HELD
Largest discrepancy: The north-south-long 158 m2 outline still contradicts the documented east-west 31x51 ft plan, and roof and gables are uniformly red-brown.
footprintProblem: wrong-shape

Stage-5 fixes visible: full inset north porch opened with recessed wall, side returns, low front walls, stone piers/columns, entrance gap/steps/beam; centred shed dormers with paired windows on both sides, red-brown shingle gables with pale molding band, and wide tripartite-style sash. No regression seen; the wrong-shape footprint cap remains.
