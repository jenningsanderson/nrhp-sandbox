---
nrhp_ref: '80001316'
name: Penwell House
state: idaho
county: custer
city: Challis
address: North Ave.
gers_id: 75ad3086-5f65-434e-9462-e19807ba5ade
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.23167483333333
lat: 44.506597666666664
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001316.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001316.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001316
sculpt: sculpt.py
anchor:
  lon: -114.23167483333333
  lat: 44.506597666666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d6aa5d13d28e5cc0639b5434d64046405f605628d28e5cc01f10e84cda4046401766a19dd38e5cc04f948444da40464046ea3d95d38e5cc038a0a52bd8404640ec6af294d58e5cc097a8de1ad84046401cef8e8cd58e5cc0f2272a1bd6404640d6aa5d13d28e5cc0639b5434d6404640
  bbox:
  - -114.231786
  - 44.506534
  - -114.231572
  - 44.506662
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

# 80001316 — Penwell House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-3 judge scores 3/3/3/4/2 = 3.00 HELD (JUDGE.md); stage-6 fix awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story Italianate/Queen Anne house, half-Georgian facade, cross gables, one-story hipped rear section, Italianate-roofed porch on square posts with scrolled/leaf brackets, west bracketed paneled bay under Italianate roof, upper gables with diamond lath designs (not modelled as star/X), corner eave brackets, thin clapboards white with black shutters, asphalt roof, central mansard balustrade removed, one-story side addition. Photo from southwest: porch front, bay left, addition right.

## Match decision

Chosen 75ad3086 v1 score25.9 dist14.1m area164m2 17.0x14.1m north of North Ave. Rejected nearest c843a48c 39m2 fragment (too small for two-story house) and 4058138e south-of-street neighbour. Assumptive <=25m, North Ave.
Anchor = footprint ring vertex-mean (-114.23167483333333, 44.506597666666664), never the NRHP point (-114.23142813099997, 44.50646157600005).
Overture 2026-12-16.0, GERS 75ad3086-5f65-434e-9462-e19807ba5ade v1, score 25.9, dist 14.1m, area 163.8m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted main block 14.6x11.8m at offset (-0.8,0.4) in u-east/v-north frame, roof form per nomination/photos (see sculpt.py `massing`).
2. Openings/features: plain dark sash/shop/door openings, bay rhythm per Section 7/photos (`openings`); no X/star window triangulation, no invented grids, lettering not modelled.
3. Refinement: bands/cornices, porch/brackets/columns (s.cyl), chimneys, pediments/quoins as documented (`refinement`).

Heights eave 6.2m / total 8.8m from nomination form and photo proportion.
Wall [0.92, 0.9, 0.84, 1] (baseColorFactor set), roof [0.3, 0.28, 0.26, 1], accent dark sash [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: Cross-gable/mansard centre approximated; shutters as dark side panels only. Mapillary not used — NPS text/photos were sufficient; SHPO not needed (digitized).

## Stage-5 fix (judge instructions applied)

Cross gables clarified (front cross gable only, no mansard tangle), west bracketed bay projecting under flat Italianate roof, black (roof-mat) shutters, corner eave brackets, plain diamond-lath gable panel (no X/star). Match still assumptive.
footprintProblem: unsure-match.
Identity: identity-held: assumptive match (score 25.9) not independently proven.

## Stage-6 fix (stage-5 final judge block applied)

Stage-5 final score 2.60 HELD (JUDGE.md). Identity-held, conservative: centred door/symmetric front, enlarged black-accent shutters both floors plus bay/addition south faces, bracketed bay corbels and corrected west glazing, shallower porch hip with capital posts, plain dark-outlined lath gable panel. Match still assumptive.
footprintProblem: unsure-match.

## Judge reviews

# Judge review — 80001316 Penwell House

Independent judge (did not sculpt this model). Stage-3 candidate
(`rounds/stage-3.gltf`) rendered in 4 rotations (azimuth 45/135/225/315)
and compared against nomination Section 7 evidence and photo sheet in
cache-tranche2-10, plus README match/palette. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Footprint capped at 2 where footprintProblem is too-big or unsure-match.

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Assumptive match (25.9) and cross-gable/mansard centre is a messy roof intersection; bracketed bay, diamond-lath gables and black shutters barely read.
footprintProblem: unsure-match

## Assessment
Two-storey white house, porch, side addition and rear hipped section present in southwest-photo arrangement.

## Regression / detail check
Stage-3 is the first judged candidate; no prior judged round to regress
against. Openings are generally regular where present, with no invented
X/star triangulation; silhouette details noted above are missing or
simplified rather than substituted with wrong ornaments.

## Fix instructions
Verify match; clarify cross gables, projecting bracketed bay with Italianate roof, shutters and corner brackets.

Final scores: 3/2/2/4/2 = 2.60
Verdict: HELD
Largest discrepancy: Cross gable is cleaner but black shutters, bracketed bay and porch hierarchy are near-invisible over a blank lower mass; match remains assumptive.
footprintProblem: unsure-match

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Black shutters and porch posts now read on the front versus stage-5, but cross-gable roof slabs, blank side masses, unreadable bracketed bay/diamond-lath gables and the assumptive match remain.
footprintProblem: unsure-match
