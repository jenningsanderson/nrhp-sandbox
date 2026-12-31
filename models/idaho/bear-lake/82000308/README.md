---
nrhp_ref: '82000308'
name: Thomas Smedley House
state: idaho
county: bear-lake
city: Paris
address: E. 1st St. North
gers_id: fdcf65af-4893-4df8-bfd2-e22967dd8f65
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.39575350000001
lat: 42.2293085
eave_height_m: 3.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000308.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000308.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000308
sculpt: sculpt.py
anchor:
  lon: -111.39575350000001
  lat: 42.2293085
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000000e5efde51d95bc071a94a5b5c1d454087fe092e56d95bc071a94a5b5c1d454087fe092e56d95bc06e88f19a571d454000e5efde51d95bc06e88f19a571d454000e5efde51d95bc071a94a5b5c1d4540
  bbox:
  - -111.395885
  - 42.229236
  - -111.395622
  - 42.229381
publishable: false
footprint_problem: too-big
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

# 82000308 — Thomas Smedley House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Faces south; three sections U-plan: left rectangular frame cabin gable to street, center lower lateral wing with shed brick lean-to rear and shed porch front on square posts, right front-facing gabled form ridge higher than center, shed rear room; left/center lap siding, right clapboard; center 12-light sash, left tall frames two front/three west; corbelled chimneys center/left, plain right; center hall-and-parlor centered door flanking windows. Photo from southwest.

## Match decision

Point-in fdcf65af v2 score90 dist0 area348m2 bbox21.7x16, oversize merged rectangle; three documented sections inset south-aligned, remainder plinth.
Candidate fdcf65af-4893-4df8-bfd2-e22967dd8f65 v2 score 90.0 dist 0.0m area 347.5m2.
Anchor = footprint ring vertex-mean (-111.39575350000001, 42.2293085), never the NRHP point
(-111.39586958999996, 42.22929643200007).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north, rotated 0 deg);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where shingle gables meet siding.

Heights eave 3.6 m / total 7.0 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.55, 0.48, 0.4, 1], roof [0.32, 0.28, 0.25, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Section depths approximated from photo/U-plan; glazing loss not modelled.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: 348 m2 oversize outline; three sections inset on a cream slab that dominates plan margins
footprintProblem: too-big

South front reads as three sections with lower centre wing, centred door flanked by windows, porch posts and three chimneys, matching U-plan description in broad massing. End gables read partly hipped/pyramidal, rear centre volume is plain cream, siding is uniformly dark brown, and openings carry invented cross grids with sparse side/rear rhythm. Footprint cap applies.

Fix round (stage-5, candidate byte-identical, no stage-4): quiet earth plinth (cap remains); rear centre lean-to in wall material with north door/window, added side/rear openings, end-gable overhang reduced, plain sash. Scores/verdict unchanged pending re-judge.

Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: 348 m2 oversize outline; three sections inset on plinth dominating plan margins, end roofs still read pyramidal
footprintProblem: too-big
Quiet earth plinth, rear centre lean-to in wall material with north door/window, added side/rear openings and plain sash verified. South three-section U-plan with lower centre wing, porch posts and three chimneys reads in broad massing. Footprint cap applies.
