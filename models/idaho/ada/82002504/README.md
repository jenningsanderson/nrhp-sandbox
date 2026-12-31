---
nrhp_ref: '82002504'
name: Murphy, Daniel F., House
state: idaho
county: ada
city: Boise
address: 1608 N. 9th St.
gers_id: df026301-e37c-41db-bb8c-3e4788479f47
overture_version: 2
status: finished
held_reason: null
lon: -116.198423
lat: 43.628729
eave_height_m: 7.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002504.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002504.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002504
sculpt: sculpt.py
anchor:
  lon: -116.198423
  lat: 43.628729
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000098512cb7b40c5dc05dc2a1b778d0454082919735b10c5dc05dc2a1b778d0454082919735b10c5dc09d499baa7bd0454098512cb7b40c5dc09d499baa7bd0454098512cb7b40c5dc05dc2a1b778d04540
  bbox:
  - -116.19853
  - 43.628684
  - -116.198316
  - 43.628774
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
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

# 82002504 — Murphy, Daniel F., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

two-story sawn coursed ashlar Boise sandstone, hip-roofed outset toward street, square front porch in intersection of L-plan, 57ft long by 30ft wide, front porch Roman Doric columns supporting second-story corner balcony balustrade, quarry-faced random ashlar foundation, molded water table and sill course, large lower double-hung sash multi-paned upper, double casements second story with bracketed bevelled sills, east rear upper butt shingles flaring at floor line, hipped roof carved exposed rafters, crenellated pressed metal cresting, central sandstone chimney. Photo view from southwest.

## Match decision

Point-in df026301 score90 dist0 area172m2 17.2x10.0m vs documented 17.4x9.1m plus porch; neighbours rejected. Hence none.
Anchor = footprint ring vertex-mean (-116.198423, 43.628729), never the NRHP point
(-116.19846790099996, 43.62875323900005).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 7.0 m / total 9.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.7, 0.6, 0.48, 1], roof [0.44, 0.4, 0.36, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Cresting as ridge band; shingle rear as roof-tone upper band.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82002504 Murphy, Daniel F., House (stage-3)
Scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Square L-plan porch with Roman Doric columns and second-story balcony is a token slab; hip roof overshoots as a dark flap on one side.
footprintProblem: none
Evidence: NPS/photo: two-story coursed ashlar sandstone 57x30 ft, hip-roof outset, porch in L intersection Doric columns/balcony balustrade, quarry-faced foundation, water/sill courses, multi-paned sash, butt-shingle rear, cresting, central chimney. Render: ashlar mass, courses, chimney and window rhythm present; cresting token line, balcony absent. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: mass reads as a plain hip-roof rectangle; the L-plan porch/balcony sits at the corner and cresting is a row of tokens
footprintProblem: none
Candidate verified identical to stage-5 and rendered z-buffered/texture-aware (ashlar mean [0.69,0.59,0.47]) at az45/225 against the NPS photo. Coursed sandstone, water/sill courses, tall sash, Doric porch balcony and central chimney are present, but butt-shingle rear and carved rafters are absent.

## Final re-judge (stage-6)
Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Twin hip roofs remain plain oversized slabs and the cream balcony deck/porch is overscale, with the east butt-shingle wall reading as a dark awning band and cresting as chunky teeth.
footprintProblem: none
Candidate verified identical to stage-6 and rendered z-buffered/texture-aware (ashlar mean [0.71,0.60,0.47]) at az45/225 against NPS text/photo (evidence matches README/JUDGE). True L-plan, Doric porch with second-story balcony balustrade, water/sill courses, multi-paned sash, rafter tails, cresting and central chimney now read.
