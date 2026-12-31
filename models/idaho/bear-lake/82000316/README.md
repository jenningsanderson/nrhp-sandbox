---
nrhp_ref: '82000316'
name: Wallentine Farmstead
state: idaho
county: bear-lake
city: Paris
address: NW of Paris
gers_id: c8f707c7-8371-4cbe-bdbd-5df77883d653
overture_version: 1
status: finished
held_reason: null
lon: -111.412999
lat: 42.238203275000004
eave_height_m: 5.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000316.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000316.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000316
sculpt: sculpt.py
anchor:
  lon: -111.412999
  lat: 42.238203275000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000861e317a6eda5bc08970ddde7f1e4540a9c0c93670da5bc025f95b4c7d1e4540680586ac6eda5bc0801c83047b1e45404563edef6cda5bc07853db977d1e4540861e317a6eda5bc08970ddde7f1e4540
  bbox:
  - -111.413099
  - 42.2381292
  - -111.412899
  - 42.2382773
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000316 — Wallentine Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Farmhouse on hill facing southeast: tall narrow I-house, three steep gables breaking eave on long side covering wall dormers sides and balcony door center, openings repeat story below, two-over-two sash, transomed downstairs door, upper door narrow round-arched lights; asbestos siding veneer; side one-story hip porch low plank wall/Tuscan columns (boarded), rear one-story gabled ell two rear windows, enclosed shed section and ell open porch. Six outbuildings, barn about 18x9ft, granaries, garage, derrick also described. Photos from southeast (distant).

## Match decision

Nearest c8f707c7 v1 dist1.1m area134m2 rotated rectangle 12.4x11m, long side SE matches facing; farmhouse modelled in 45-degree frame, outbuildings not modelled. Next candidate 26m is an outbuilding, rejected for house.
Candidate c8f707c7-8371-4cbe-bdbd-5df77883d653 v1 score 38.9 dist 1.1m area 134.4m2.
Anchor = footprint ring vertex-mean (-111.412999, 42.238203275000004), never the NRHP point
(-111.41289331199994, 42.23819746300006).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north, rotated 45 deg);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where shingle gables meet siding.

Heights eave 5.2 m / total 8.8 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.65, 0.63, 0.58, 1], roof [0.32, 0.28, 0.25, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: One of several farmstead buildings; only farmhouse modelled. Distant photos, dormer/porch detail from text.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/3/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: Three wall dormers are inset in roof slope rather than steep gables breaking eave, and openings below misalign
footprintProblem: one-of-several

Tall narrow I-house in 45-degree frame with three dormers, repeated openings, side hip porch and rear gabled ell matches distant southeast photo; only farmhouse of the farmstead is modelled, which is not a cap. Asbestos siding reads grey-brown clapboard with herringbone gable UVs, dormer/balcony-door relationship is weak, and roof plan overhangs the 134 m2 outline. Below pass mean.

Fix round (stage-5, candidate byte-identical, no stage-4): three steep wall dormers moved proud breaking the eave (fronts ahead of wall/eave line), centre balcony door aligned over entry, roof overhang reduced, side-porch door added, plain sash. Scores/verdict unchanged pending re-judge.

Final scores: 4/3/4/3/4 = 3.6
Verdict: PASS
Largest discrepancy: Only farmhouse modelled of farmstead with six outbuildings; asbestos siding reads grey-brown clapboard with herringbone gable UVs
footprintProblem: one-of-several
Fixes verified: three steep wall dormers proud breaking eave, centre balcony door aligned over entry, roof overhang reduced, side-porch door added, plain sash. Tall narrow I-house in rotated frame with repeated openings, side hip porch and rear gabled ell matches southeast photo and fills house footprint; one-of-several is not a cap.
