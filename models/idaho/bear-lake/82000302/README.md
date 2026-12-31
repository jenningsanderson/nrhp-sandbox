---
nrhp_ref: '82000302'
name: Shepherd, Ted, Cottage
state: idaho
county: bear-lake
city: Paris
address: N. 1st, West
gers_id: 58c2d524-f59f-4b12-85e6-b81f71d602e1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.404617
lat: 42.2283575
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000302.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000302.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000302
sculpt: sculpt.py
anchor:
  lon: -111.404617
  lat: 42.2283575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000014cd0358e4d95bc09be5b2d1391d454014cd0358e4d95bc0416667d13b1d4540d8666325e6d95bc0416667d13b1d4540d8666325e6d95bc09be5b2d1391d454014cd0358e4d95bc09be5b2d1391d4540
  bbox:
  - -111.404672
  - 42.228327
  - -111.404562
  - 42.228388
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000302 — Shepherd, Ted, Cottage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Ted Shepherd cottage late-19th N 1st West: rectangular 1.5-story frame narrow end east, curious jerkin-headed gambrel roof sides brought forward front, boldly perforated bargeboards discs/I/ quatrefoils and porch eave trim, pair sash centred gable, shed porch crosses east elevation, south side two doors two windows AB-AB gabled wall dormers perforated flared bargeboards, two interior chimneys, wide wooden shingle siding. Photo from east.

## Match decision

Assumptive nearest chosen 58c2d524 v2 score32.2 dist7.8m area61m2 9.1x6.8m (score<34, <=25m); narrow EW depth/narrow east end converge, identity unsure-match. 96060542 square farther rejected.
Anchor = footprint ring vertex-mean (-111.404617, 42.2283575), never the NRHP point
(-111.40446745999998, 42.22832072500006).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 3.4 m / total 6.2 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.66, 0.58, 0.48, 1], roof [0.4, 0.36, 0.32, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Perforated trim as bracket row only; jerkin front approximated gambrel gable inset.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000302

Scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: The east jerkin-headed gambrel gable face is missing, leaving the pair of gable sash floating in a white triangular void.
footprintProblem: unsure-match

South side AB-AB door/window arrangement with two gabled wall dormers, shed porch crossing the east elevation, wide shingle/shiplap texture and two interior chimneys are present, but dormer lights carry invented cross mullions and perforated bargeboards are only a bracket row. Identity is an assumptive nearest footprint 7.8 m from the NRHP point, so unsure-match caps the verdict.

## Fix round (stage-5)

East jerkin-headed gambrel gable face closed in wall material (pair of sash no longer floating in a void), clipped flat gambrel top, bargeboard edge following the profile, dormer cross mullions removed (plain framed sash). Unsure-match cap remains; no identity evidence fabricated.
Scores/verdict above unchanged; separate re-judge follows.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity is an assumptive nearest footprint 7.8 m from the NRHP point, so unsure-match caps the verdict; perforated bargeboards remain only a simple bracket row.
footprintProblem: unsure-match

Fix verified: east jerkin-headed gambrel gable face is closed in wall material so the pair of gable sash no longer floats in a void, clipped flat gambrel top and bargeboard edge follow the profile, dormer cross mullions removed for plain framed sash. South AB-AB door/window arrangement, two gabled wall dormers, east shed porch, shingle/shiplap texture and two interior chimneys are present with no regression.
