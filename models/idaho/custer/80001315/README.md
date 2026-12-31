---
nrhp_ref: '80001315'
name: Peck, Bill, House
state: idaho
county: custer
city: Challis
address: 16 Main Ave.
gers_id: 4ffab3da-2e11-4ca8-af43-0a17a53fe38f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.2390285
lat: 44.5050628
eave_height_m: 3.3
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001315.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001315.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001315
sculpt: sculpt.py
anchor:
  lon: -114.2390285
  lat: 44.5050628
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003325485b4b8f5cc01d3fafd3a34046405c001aa54b8f5cc074d42c2ba8404640bb021b214d8f5cc0fd2d01f8a7404640912749d74c8f5cc0a69883a0a34046403325485b4b8f5cc01d3fafd3a3404640
  bbox:
  - -114.2390826
  - 44.5049935
  - -114.2389744
  - 44.5051321
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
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

# 80001315 — Peck, Bill, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-3 judge scores 4/3/4/4/2 = 3.40 HELD (JUDGE.md); stage-6 fix awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

One-story classic cottage, truncated hip roof over cubical massing, hip-roofed porches south/north/west, front porch turned pillars + scroll brackets, centered corbelled brick chimney, narrow white shiplap, red window frames/porch brackets (pale trim modelled), three openings each south/east/west, south door flanked by windows. Photo from southeast: hip roof, chimney, bluff behind.

## Match decision

Chosen 4ffab3da v2 score90 point-in area106m2 8.6x15.3m. Modelled cubical main block + porches within long footprint; north extension demoted as porch/addition.
Anchor = footprint ring vertex-mean (-114.2390285, 44.5050628), never the NRHP point (-114.23904203599994, 44.50507055000003).
Overture 2026-12-16.0, GERS 4ffab3da-2e11-4ca8-af43-0a17a53fe38f v2, score 90.0, dist 0.0m, area 106.3m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted main block 8.4x9.2m at offset (0,-1.5) in u-east/v-north frame, roof form per nomination/photos (see sculpt.py `massing`).
2. Openings/features: plain dark sash/shop/door openings, bay rhythm per Section 7/photos (`openings`); no X/star window triangulation, no invented grids, lettering not modelled.
3. Refinement: bands/cornices, porch/brackets/columns (s.cyl), chimneys, pediments/quoins as documented (`refinement`).

Heights eave 3.3m / total 5.3m from nomination form and photo proportion.
Wall [0.92, 0.9, 0.84, 1] (baseColorFactor set), roof [0.52, 0.5, 0.47, 1], accent dark sash [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: Footprint longer than cubical house; main-block position estimated. Mapillary not used — NPS text/photos were sufficient; SHPO not needed (digitized).

## Stage-5 fix (judge instructions applied)

Cubical main block placed in south part of long footprint (8.4x8.4 m), north extent demoted to low porch/addition mass; dark-red proxy (roof-mat) window frames, porch brackets and pillar capitals (palette has no red mat), turned pillars retained.
footprintProblem: too-big.

## Stage-6 fix (stage-5 final judge block applied)

Stage-5 final score 3.00 HELD (JUDGE.md). Hip/porch roofs slimmed (main overhang 0.22 m, truncated inset, no top slab; low shallow porch hips), wide dark-accent frames/brackets/capitals/frieze proxy documented red (no red material), corbelled dark chimney stack with cap. North extent still estimated within long footprint.
footprintProblem: too-big.

## Judge reviews

# Judge review — 80001315 Peck, Bill, House

Independent judge (did not sculpt this model). Stage-3 candidate
(`rounds/stage-3.gltf`) rendered in 4 rotations (azimuth 45/135/225/315)
and compared against nomination Section 7 evidence and photo sheet in
cache-tranche2-10, plus README match/palette. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Footprint capped at 2 where footprintProblem is too-big or unsure-match.

Scores: 4/3/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Footprint is long (8.6x15.3 m) for a cubical cottage and main-block position/north extension are estimated, capping footprint despite a good model; red frames/brackets are pale.
footprintProblem: too-big

## Assessment
Truncated hip over cubical mass, porches on multiple sides, centered chimney and three-opening rhythm match southeast photo.

## Regression / detail check
Stage-3 is the first judged candidate; no prior judged round to regress
against. Openings are generally regular where present, with no invented
X/star triangulation; silhouette details noted above are missing or
simplified rather than substituted with wrong ornaments.

## Fix instructions
Verify main-block placement within long footprint; red window frames/porch brackets, turned pillars/scroll brackets.

Final scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Cubical block and porches read, but hip/porch roofs are oversized slabs and documented red frames/brackets and corbelled chimney do not read; north extent estimated.
footprintProblem: too-big

Final scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Cleaner truncated hip and porch posts than stage-5, but documented red window frames/brackets are absent (dark/pale trim) and main-block placement in the long footprint remains estimated.
footprintProblem: too-big
