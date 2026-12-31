---
nrhp_ref: '80001306'
name: Chivers, Bill, House
state: idaho
county: custer
city: Challis
address: 3rd St.
gers_id: 873eda59-8be9-4977-a557-b6362f6d39d1
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.23604900000001
lat: 44.506044
eave_height_m: 3.3
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001306.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001306.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001306
sculpt: sculpt.py
anchor:
  lon: -114.23604900000001
  lat: 44.506044
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fd8348861c8f5cc0537b116dc7404640fd8348861c8f5cc0f5da6cacc4404640761c3f541a8f5cc0f5da6cacc4404640761c3f541a8f5cc0537b116dc7404640fd8348861c8f5cc0537b116dc7404640
  bbox:
  - -114.236116
  - 44.506002
  - -114.235982
  - 44.506086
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

# 80001306 — Chivers, Bill, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-3 judge scores 3/3/3/4/2 = 3.00 HELD (JUDGE.md); stage-5 fix awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

One-story Queen Anne / colonial revival house, white clapboard, lateral facade, pedimented gable over forward ell with diagonal corners, porch with turned/carved brackets, Queen Anne upper panes in ell window, one-over-one and six-over-six sash with molded heads, dark green trim (pale trim modelled), stone foundation, asphalt roof. Photo from southwest: ell left, porch centre-right, chimney.

## Match decision

Chosen 873eda59 v4 score28 dist12.0m area99m2 10.6x9.3m. Rejected nearest 213fa36c 35.8m2 fragment (too small for house, part of Hosford cluster) and f530c7b9 named Emmett Hosford House (separate ref). Assumptive <=25m, 3rd St.
Anchor = footprint ring vertex-mean (-114.23604900000001, 44.506044), never the NRHP point (-114.23617224699996, 44.50590135700003).
Overture 2026-12-16.0, GERS 873eda59-8be9-4977-a557-b6362f6d39d1 v4, score 28.0, dist 12.0m, area 98.8m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted main block 10.4x8.8m at offset (0,0) in u-east/v-north frame, roof form per nomination/photos (see sculpt.py `massing`).
2. Openings/features: plain dark sash/shop/door openings, bay rhythm per Section 7/photos (`openings`); no X/star window triangulation, no invented grids, lettering not modelled.
3. Refinement: bands/cornices, porch/brackets/columns (s.cyl), chimneys, pediments/quoins as documented (`refinement`).

Heights eave 3.3m / total 5.6m from nomination form and photo proportion.
Wall [0.92, 0.9, 0.84, 1] (baseColorFactor set), roof [0.38, 0.36, 0.34, 1], accent dark sash [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: Ell/porch split estimated from photo within footprint bbox. Mapillary not used — NPS text/photos were sufficient; SHPO not needed (digitized).

## Stage-5 fix (judge instructions applied)

Roof pitch lowered, ell rebuilt with diagonal (chamfered) front corners, porch posts shortened with dark (roof-mat) trim/brackets, Queen Anne ell window with plain upper-pane rail. Match remains assumptive.
footprintProblem: unsure-match.
Identity: identity-held: assumptive match (score 28, 12 m) not independently proven.

## Judge reviews

# Judge review — 80001306 Chivers, Bill, House

Independent judge (did not sculpt this model). Stage-3 candidate
(`rounds/stage-3.gltf`) rendered in 4 rotations (azimuth 45/135/225/315)
and compared against nomination Section 7 evidence and photo sheet in
cache-tranche2-10, plus README match/palette. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Footprint capped at 2 where footprintProblem is too-big or unsure-match.

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Assumptive match (score 28, 12 m) with ell/porch split estimated; roof masses are over-steep and porch posts over-long versus the low lateral facade in the southwest photo.
footprintProblem: unsure-match

## Assessment
White clapboard, forward ell, porch and chimney present; Queen Anne panes, diagonal ell corners, brackets and dark-green trim missing/pale.

## Regression / detail check
Stage-3 is the first judged candidate; no prior judged round to regress
against. Openings are generally regular where present, with no invented
X/star triangulation; silhouette details noted above are missing or
simplified rather than substituted with wrong ornaments.

## Fix instructions
Verify identity, lower roof pitch, restore ell diagonal corners and regular sash rhythm, shorten porch posts, dark trim.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity remains assumptive (score 28, 12 m) and the roof/porch still read steep and long-posted against the low lateral facade.
footprintProblem: unsure-match
