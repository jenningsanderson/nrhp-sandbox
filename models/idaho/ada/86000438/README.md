---
nrhp_ref: '86000438'
name: Goreczky, Anton, House
state: idaho
county: ada
city: Boise
address: 1601 N. Seventh St.
gers_id: 7cfbe96f-9019-4130-b223-7590464b57b9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.19598675
lat: 43.637167500000004
eave_height_m: 5.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000438.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000438.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000438
sculpt: sculpt.py
anchor:
  lon: -116.19598675
  lat: 43.637167500000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000090847d3b890c5dc01bf33ae290d14540e833a0de8c0c5dc04b77d7d990d14540e833a0de8c0c5dc0dc9f8b868cd14540a8c64b37890c5dc0ac1bef8e8cd1454090847d3b890c5dc01bf33ae290d14540
  bbox:
  - -116.196098
  - 43.637101
  - -116.195875
  - 43.637234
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

# 86000438 — Goreczky, Anton, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Queen Anne one-and-one-half-story wood on sandstone foundation, corner lot, front-gable roof with lower cross gable forming south-facing T plan, one-story gabled kitchen at back, two inset entry porches, front wrap-around porch corner entry with cantilevered gable dormer pediment on large brackets, turned posts/spindle arches/balustrade, second kitchen porch, Stick king-post front gable bracket, lace spindle cross-gable bracket, patterned shingle gables, shiplap first floor, cross-gable upper overhangs cutaway bay on brackets. Photos view from south and southeast porch detail.

## Match decision

Chosen 7cfbe96f dist26.3 area262m2 18.0x14.6m two floors, easternmost west-side house at NW corner of Seventh/Sherman; 8f71ee26 (rotated, west) and 48773e42 (east across Seventh) rejected, but NRHP point offset leaves identity not fully proven, hence unsure-match. Extant private residence 2023.
Anchor = footprint ring vertex-mean (-116.19598675, 43.637167500000004), never the NRHP point
(-116.19612051099995, 43.63747075300006).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0.4 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 5.6 m / total 9.2 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.8, 0.74, 0.64, 1], roof [0.38, 0.34, 0.3, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Footprint larger than house body (porches/kitchen); spindlework omitted; bay squared.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 86000438 Goreczky, Anton, House (stage-3)
Scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Front cutaway bay is a huge dark slab, wrap porch has solid parapet without spindle work, and Stick/spindle gable brackets are absent.
footprintProblem: unsure-match
Evidence: NPS/photo: Queen Anne 1.5-story wood sandstone foundation, front/cross gable T plan, kitchen ell, inset/wrap porches cantilevered dormer pediment, turned posts/spindle arches, king-post/lace brackets, patterned shingle gables, shiplap first floor. Render: cross-gable mass, porch and kitchen ell present; dormer token, materials undifferentiated. NRHP point offset leaves identity unproven, cap unsure-match. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Stick/spindle gable brackets are absent and the cross-gable/kitchen ell merge into a long block
footprintProblem: unsure-match
Candidate verified identical to stage-5 and rendered z-buffered/texture-aware (mean [0.75,0.69,0.60]) at az45/225 against NPS photos. Wrap porch with posts/rail, cutaway bay and cross-gable T-plan are present; NRHP-point offset leaves identity unproven, capping footprint fit at 2.
