---
nrhp_ref: '82000306'
name: Les and Hazel Shepherd Bungalow
state: idaho
county: bear-lake
city: Paris
address: 185 Main St.
gers_id: 60a1b864-b965-49a6-bd47-1d379fbaf90e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.40147300000001
lat: 42.230731
eave_height_m: 3.4
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000306.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000306.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000306
sculpt: sculpt.py
anchor:
  lon: -111.40147300000001
  lat: 42.230731
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e60819c8b3d95bc030629f008a1d4540e60819c8b3d95bc032ca332f871d4540299485afafd95bc032ca332f871d4540299485afafd95bc030629f008a1d4540e60819c8b3d95bc030629f008a1d4540
  bbox:
  - -111.401598
  - 42.230688
  - -111.401348
  - 42.230774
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

# 82000306 — Les and Hazel Shepherd Bungalow

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story rectangular brick bungalow, narrow end east on Main, low proportions, wide filled eaves, Prairie suggestion; hipped roof, large gabled dormers front and right side; entry porch ell-shaped inset left front on massive brick piers/low brick wall; large horizontal window right facade; buff brick, concrete sills/porch coping, wide board band below eave with toothed molding, shiplap dormers, exposed rafters. Photo from east. Small frame barn to rear probably unrelated.

## Match decision

Point-in 60a1b864 v2 score90 dist0 area196m2 bbox20.6x9.5; east 11.7m is bungalow, west remainder (rear barn/lot fabric) demoted to plinth. Southern candidate is Pendrey Cottage, rejected.
Candidate 60a1b864-b965-49a6-bd47-1d379fbaf90e v2 score 90.0 dist 0.0m area 195.9m2.
Anchor = footprint ring vertex-mean (-111.40147300000001, 42.230731), never the NRHP point
(-111.40145334699997, 42.23076301000003).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north, rotated 0 deg);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where shingle gables meet siding.

Heights eave 3.4 m / total 6.5 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.72, 0.58, 0.42, 1], roof [0.32, 0.28, 0.25, 1],
accent [0.1, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Dormer lozenge glazing simplified to plain sash; rear barn not modelled.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/2/2/3/2 = 2.4
Verdict: HELD
Largest discrepancy: Inset ell entry porch on massive brick piers is absent from east front; overscaled chimney-like stack instead
footprintProblem: too-big

Hipped bungalow massing, buff brick and large horizontal window are present, but east front shows a huge four-pane window and two-light dormer rather than documented inset porch left, door, plate-glass window right and four square dormer lights; no chimney is documented. Side dormer/window are sparse. Outline 196 m2 overstates east bungalow and west remainder is a cream slab in plan. Footprint cap applies.

Fix round (stage-5, candidate byte-identical, no stage-4): inset ell entry porch cut open on east front (back/side walls, massive brick piers, low brick wall with concrete coping, beam, door visible); plate-glass window right reduced plain; shiplap dormers smaller/cream; board band no longer crosses porch; quiet earth plinth (cap remains). Scores/verdict unchanged pending re-judge.

Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: 196 m2 outline overstates east bungalow; front dormer underscaled with single light vs four square lights, porch piers barely legible
footprintProblem: too-big
Inset ell porch is now cut open on east front with door, low wall/coping and plate-glass window reduced plain; shiplap dormers smaller, board band clear of porch, quiet earth plinth. Hipped buff-brick massing reads, but overscaled chimney-like stack remains and footprint cap applies.
