---
nrhp_ref: '80001318'
name: Smith, Henry, House
state: idaho
county: custer
city: Challis
address: 5th St.
gers_id: 1c50b9b6-2d59-42de-84c8-d13be9e678d1
overture_version: 2
status: finished
held_reason: null
lon: -114.233883
lat: 44.503564499999996
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001318.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001318.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001318
sculpt: sculpt.py
anchor:
  lon: -114.233883
  lat: 44.503564499999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000069c9e369f98e5cc0c3efa65b7640464069c9e369f98e5cc072fdbb3e734046402942ea76f68e5cc072fdbb3e734046402942ea76f68e5cc0c3efa65b7640464069c9e369f98e5cc0c3efa65b76404640
  bbox:
  - -114.233973
  - 44.503517
  - -114.233793
  - 44.503612
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001318 — Smith, Henry, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-3 judge scores 4/3/3/4/3 = 3.40 HELD (JUDGE.md); stage-5 fix awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

One-and-a-half-story rectangular white thin-clapboard house, one-story hip-roofed porch on thin square posts with broader bases sheltering paneled oval-light front door, plate-glass window with diamond-light upper pane right of door (plain sash modelled), one-over-one sash thin molded heads, asphalt roof, brick chimney single outset course. Photo from southwest: gable left, long side, porch.

## Match decision

Chosen 1c50b9b6 v2 score31.5 dist8.5m area150m2 14.3x10.5m. Rejected distant courthouse/sheriff/post-office name-similarity candidates (wrong identity). Assumptive <=25m, 5th St.
Anchor = footprint ring vertex-mean (-114.233883, 44.503564499999996), never the NRHP point (-114.23407959099995, 44.503600008000035).
Overture 2026-12-16.0, GERS 1c50b9b6-2d59-42de-84c8-d13be9e678d1 v2, score 31.5, dist 8.5m, area 150.1m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted main block 13.8x9.8m at offset (0,0) in u-east/v-north frame, roof form per nomination/photos (see sculpt.py `massing`).
2. Openings/features: plain dark sash/shop/door openings, bay rhythm per Section 7/photos (`openings`); no X/star window triangulation, no invented grids, lettering not modelled.
3. Refinement: bands/cornices, porch/brackets/columns (s.cyl), chimneys, pediments/quoins as documented (`refinement`).

Heights eave 3.6m / total 6.2m from nomination form and photo proportion.
Wall [0.92, 0.9, 0.84, 1] (baseColorFactor set), roof [0.38, 0.36, 0.34, 1], accent dark sash [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: Porch position west/south from photo; diamond lights not modelled. Mapillary not used — NPS text/photos were sufficient; SHPO not needed (digitized).

## Stage-5 fix (judge instructions applied)

Porch enlarged/centred over door + plate-glass window on thin posts with broader bases, documented diamond-light upper pane and oval-light door modelled, eave band for facade hierarchy.
footprintProblem: none.

## Judge reviews

# Judge review — 80001318 Smith, Henry, House

Independent judge (did not sculpt this model). Stage-3 candidate
(`rounds/stage-3.gltf`) rendered in 4 rotations (azimuth 45/135/225/315)
and compared against nomination Section 7 evidence and photo sheet in
cache-tranche2-10, plus README match/palette. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Footprint capped at 2 where footprintProblem is too-big or unsure-match.

Scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Porch is small/offset and plate-glass diamond-light window beside oval-light door is plain; long side openings are present but facade hierarchy is weak.
footprintProblem: none

## Assessment
One-and-a-half-storey white rectangular house, gable, chimney and hip porch match southwest photo proportions.

## Regression / detail check
Stage-3 is the first judged candidate; no prior judged round to regress
against. Openings are generally regular where present, with no invented
X/star triangulation; silhouette details noted above are missing or
simplified rather than substituted with wrong ornaments.

## Fix instructions
Enlarge/centre porch on thin posts with broader bases, plate-glass + diamond upper pane, oval-light door.

Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Diamond-light plate glass and oval-light door are modelled but small at map scale; porch, long side sash and gable hierarchy otherwise match the photo.
footprintProblem: none
