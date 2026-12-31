---
nrhp_ref: '80001321'
name: Twin Peaks Sports
state: idaho
county: custer
city: Challis
address: Main Ave.
gers_id: 87d384c7-5e33-4a16-8721-7d0c84b7a321
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.2337745
lat: 44.5053485
eave_height_m: 6.3
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001321.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001321.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001321
sculpt: sculpt.py
anchor:
  lon: -114.2337745
  lat: 44.5053485
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000022516859f78e5cc0492f6af7ab404640a0c03bf9f48e5cc0492f6af7ab404640a0c03bf9f48e5cc0e065868db240464022516859f78e5cc0e065868db240464022516859f78e5cc0492f6af7ab404640
  bbox:
  - -114.233847
  - 44.505248
  - -114.233702
  - 44.505449
publishable: false
footprint_problem: unsure-match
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

# 80001321 — Twin Peaks Sports

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-3 judge scores 3/3/3/4/2 = 3.00 HELD (JUDGE.md); stage-5 fix awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story gable-roofed commercial structure, stepped false front molded cornice, hooded corner entrance, rows of one-over-one sash upper story, lower rear apartment entrances + multi-paned front window, matching one-story east section with cornice/transomed paneled door, grey shiplap white trim, shingled awning/sign alterations. Photo from southwest: stepped false front south, long west side, one-story section right/east.

## Match decision

Chosen 87d384c7 v2 score28.3 dist11.7m area256m2 11.5x22.2m long N-S main block. Rejected 580c0b2b/d8de4486 west neighbours. East one-story section modelled as front-east subdivision within footprint (no separate east footprint). Assumptive <=25m, Main Ave.
Anchor = footprint ring vertex-mean (-114.2337745, 44.5053485), never the NRHP point (-114.23399450199997, 44.505398471000035).
Overture 2026-12-16.0, GERS 87d384c7-5e33-4a16-8721-7d0c84b7a321 v2, score 28.3, dist 11.7m, area 255.8m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted main block 11.3x21.8m at offset (0,0) in u-east/v-north frame, roof form per nomination/photos (see sculpt.py `massing`).
2. Openings/features: plain dark sash/shop/door openings, bay rhythm per Section 7/photos (`openings`); no X/star window triangulation, no invented grids, lettering not modelled.
3. Refinement: bands/cornices, porch/brackets/columns (s.cyl), chimneys, pediments/quoins as documented (`refinement`).

Heights eave 6.3m / total 8.2m from nomination form and photo proportion.
Wall [0.52, 0.53, 0.52, 1] (baseColorFactor set), roof [0.38, 0.36, 0.34, 1], accent dark sash [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: East section may extend beyond footprint / be demolished; capped within footprint. Mapillary not used — NPS text/photos were sufficient; SHPO not needed (digitized).

## Stage-5 fix (judge instructions applied)

Stepped false front raised in two steps with white cornice, hooded corner entrance on posts, wide multi-paned storefront, white trim bands; one-storey east section kept distinct within footprint (extent unverified, no separate east footprint in match record).
footprintProblem: unsure-match.
Identity: identity-held: match score 28.3, east-section extent unverified.

## Judge reviews

# Judge review — 80001321 Twin Peaks Sports

Independent judge (did not sculpt this model). Stage-3 candidate
(`rounds/stage-3.gltf`) rendered in 4 rotations (azimuth 45/135/225/315)
and compared against nomination Section 7 evidence and photo sheet in
cache-tranche2-10, plus README match/palette. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Footprint capped at 2 where footprintProblem is too-big or unsure-match.

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Stepped false front and hooded corner entrance/storefront barely read, and the one-storey east section is inset inside the main footprint rather than beside it; match score 28.3.
footprintProblem: unsure-match

## Assessment
Grey shiplap two-storey long block, upper sash row and lower section present; white trim/cornice weak.

## Regression / detail check
Stage-3 is the first judged candidate; no prior judged round to regress
against. Openings are generally regular where present, with no invented
X/star triangulation; silhouette details noted above are missing or
simplified rather than substituted with wrong ornaments.

## Fix instructions
Verify east-section extent; stepped parapet/cornice, hooded corner entry, multi-paned storefront, white trim.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Stepped false front, hooded corner and storefront read better, but steps are small and the one-storey east section extent/match remain unverified.
footprintProblem: unsure-match
