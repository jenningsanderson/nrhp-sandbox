---
nrhp_ref: '80001308'
name: Chivers, Thomas, House
state: idaho
county: custer
city: Challis
address: Challis Creek Rd.
gers_id: b7d5effa-f7e2-46e8-99c9-294169fd03af
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.23155733333333
lat: 44.507392
eave_height_m: 6.1
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001308.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001308.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001308
sculpt: sculpt.py
anchor:
  lon: -114.23155733333333
  lat: 44.507392
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000094a12aa6d28e5cc0d2e0b6b6f04046407ec7f0d8cf8e5cc0d2e0b6b6f04046407ec7f0d8cf8e5cc01268b0a9f340464088f37002d38e5cc01268b0a9f340464088f37002d38e5cc0e3175e49f240464094a12aa6d28e5cc0e3175e49f240464094a12aa6d28e5cc0d2e0b6b6f0404640
  bbox:
  - -114.231629
  - 44.507346
  - -114.231436
  - 44.507436
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001308 — Chivers, Thomas, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-3 judge scores 3/3/2/3/2 = 2.60 HELD (JUDGE.md); stage-5 fix awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story Queen Anne / colonial revival house, cross gables, one-story hipped front porch and hipped rear wrap addition, oval-light front door, stained-glass bay window, enclosed eaves with returns, molded window heads, rough-cut clapboards buff with brown trim, rock foundation. Photo from northwest: tall gable front, bay below, porch right.

## Match decision

Chosen b7d5effa v4 score9.4 dist30.6m area143m2 15.3x9.9m height5.57m: only two-story-scale footprint near point. Rejected be640f6f 95m2 height3.40m one-story neighbour and distant named school/BLM/elementary footprints (wrong identity). NRHP point is UTM-rounded; reassignment by size/height convergence, flagged assumptive.
Anchor = footprint ring vertex-mean (-114.23155733333333, 44.507392), never the NRHP point (-114.23201384699996, 44.50737604400007).
Overture 2026-12-16.0, GERS b7d5effa-f7e2-46e8-99c9-294169fd03af v4, score 9.4, dist 30.6m, area 143.2m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted main block 13.6x9.6m at offset (1.8,0) in u-east/v-north frame, roof form per nomination/photos (see sculpt.py `massing`).
2. Openings/features: plain dark sash/shop/door openings, bay rhythm per Section 7/photos (`openings`); no X/star window triangulation, no invented grids, lettering not modelled.
3. Refinement: bands/cornices, porch/brackets/columns (s.cyl), chimneys, pediments/quoins as documented (`refinement`).

Heights eave 6.1m / total 8.6m from nomination form and photo proportion.
Wall [0.88, 0.8, 0.64, 1] (baseColorFactor set), roof [0.38, 0.36, 0.34, 1], accent dark sash [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: Distance exceeds 25m assumptive band; match held for judge. Cross-gable split from photo. Mapillary not used — NPS text/photos were sufficient; SHPO not needed (digitized).

## Stage-5 fix (judge instructions applied)

Identity NOT proven (30.6 m, score 9.4, Challis Creek Rd. with no house number in nomination/match record): geometry kept conservative, no invented detail beyond documented form. Hipped porch moved to north front, projecting stained-glass bay added, oval-light door, brown (roof-mat) trim. Flagged identity-held.
footprintProblem: unsure-match.
Identity: identity-held: 30.6 m / score 9.4 match unproven; verify identity before any footprint claim.

## Judge reviews

# Judge review — 80001308 Chivers, Thomas, House

Independent judge (did not sculpt this model). Stage-3 candidate
(`rounds/stage-3.gltf`) rendered in 4 rotations (azimuth 45/135/225/315)
and compared against nomination Section 7 evidence and photo sheet in
cache-tranche2-10, plus README match/palette. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Footprint capped at 2 where footprintProblem is too-big or unsure-match.

Scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Match is 30.6 m away at score 9.4, outside the assumptive band; hipped porch is a flat slab and the stained-glass bay/oval-light door do not read.
footprintProblem: unsure-match

## Assessment
Two-storey cross-gabled buff house with rear wrap mass and regular upper sash is present; eave returns/molded heads/brown trim weak.

## Regression / detail check
Stage-3 is the first judged candidate; no prior judged round to regress
against. Openings are generally regular where present, with no invented
X/star triangulation; silhouette details noted above are missing or
simplified rather than substituted with wrong ornaments.

## Fix instructions
Confirm footprint identity first; then hipped porch roof, projecting bay, oval-light door, brown trim.

Final scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Identity unproven at 30.6 m/score 9.4; projecting stained-glass bay and oval-light door still do not read and front sash are a regular invented grid.
footprintProblem: unsure-match
