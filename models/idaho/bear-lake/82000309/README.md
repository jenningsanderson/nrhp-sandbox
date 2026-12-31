---
nrhp_ref: '82000309'
name: George Spencer House
state: idaho
county: bear-lake
city: Paris
address: Center St. and N. 1st East
gers_id: 35db7f0b-7516-4120-a823-dd0985c360a9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.39765916666666
lat: 42.227304833333335
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000309.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000309.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000309
sculpt: sculpt.py
anchor:
  lon: -111.39765916666666
  lat: 42.227304833333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000062d246074d95bc08753e6e61b1d454005f9d9c875d95bc0eeb43522181d4540130f289b72d95bc0a87004a9141d4540314278b471d95bc0b3b6291e171d45407eab75e272d95bc04dbd6e11181d4540c68b852172d95bc0f33d23111a1d4540062d246074d95bc08753e6e61b1d4540
  bbox:
  - -111.397814
  - 42.227193
  - -111.397565
  - 42.227414
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000309 — George Spencer House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Pale salmon brick; main east section full two-story gable-roofed rectangle narrow end south to Center, entry left, two two-over-two sash right, repeated upstairs with balcony door left; one-story gabled ell west, low hip-roofed rear intersection with rear entrance; segmental arches squared at header tops, outset sills, double-width corbelled chimney centered on ridge, French balcony doors, slender square porch posts, small square Queen Anne window rear hip, bed moldings. Photo from southwest.

## Match decision

Point-in 35db7f0b v2 score90 dist0 area259m2 but outline is a diagonal merged hexagon (bbox20.5x24.4), not the documented orthogonal plan; main+ell+rear hip inset axis-aligned, outline demoted to plinth. Small southern candidates rejected as outbuildings/neighbours.
Candidate 35db7f0b-7516-4120-a823-dd0985c360a9 v2 score 90.0 dist 0.0m area 258.9m2.
Anchor = footprint ring vertex-mean (-111.39765916666666, 42.227304833333335), never the NRHP point
(-111.39761374799997, 42.22721896000007).
footprintProblem: wrong-shape

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north, rotated 0 deg);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where shingle gables meet siding.

Heights eave 6.4 m / total 9.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.76, 0.55, 0.42, 1], roof [0.32, 0.28, 0.25, 1],
accent [0.1, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Balcony is later metal replacement; modelled as slab/rail. Exact ell junction approximated.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: Diagonal 259 m2 outline does not match orthogonal main-plus-ell plan; cream diagonal plinth dominates plan
footprintProblem: wrong-shape

Pale salmon brick, two-storey main block, one-storey west ell, balcony door/rail, chimneys and segmental-arch intent are present. Main roof reads as a truncated hip/pyramid from south instead of front gable, window heads are round-arched rather than squared segmental, and rear/side openings are sparse. Model is inset axis-aligned on a wrong-shape footprint. Footprint cap applies.

Fix round (stage-5, candidate byte-identical, no stage-4): quiet earth plinth on wrong-shape outline (cap remains); proud front gable triangle, squared segmental headers with plain sash replacing round arches, added rear openings. Scores/verdict unchanged pending re-judge.

Final scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: Diagonal 259 m2 outline does not match orthogonal main-plus-ell plan; plinth dominates plan
footprintProblem: wrong-shape
Quiet earth plinth, proud front gable, squared segmental headers with plain sash and added rear openings verified. Pale salmon brick, two-storey main, west ell and balcony door/rail present, but front gable triangle is shingle-textured and model sits inset on wrong-shape footprint. Cap applies.
