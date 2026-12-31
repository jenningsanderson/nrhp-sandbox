---
nrhp_ref: '92001137'
name: Brook Ramble
state: delaware
county: new_castle
city: Townsend
address: Jct. of Co. Rds. 458 and 459, Appoquinimink Hundred
gers_id: 96dc9244-e66d-4131-ad4f-152e29d4703c
overture_version: 2
status: finished
lon: -75.73187007142857
lat: 39.40238527142857
eave_height_m: 7.2
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001137.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001137.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001137
anchor:
  lon: -75.73187007142857
  lat: 39.40238527142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a576757dd5ee52c07b5a8f0c83b34340e4709ccad8ee52c076cb69aa82b343405083b3a5d8ee52c0b808e7ae80b3434044f23a87d7ee52c08eb74bd180b343408080b56ad7ee52c07ddcc8867fb343406fa8ce59d5ee52c01e02a2bb7fb34340a576757dd5ee52c07b5a8f0c83b34340
  bbox:
  - -75.7319819
  - 39.4023293
  - -75.7317719
  - 39.4024368
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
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

# 92001137 — Brook Ramble

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Built circa 1810, 'two-and-a-half story, three-[bay] brick building approximately 28' x 33' with a 27' x 17' original service wing... double-pile, side-passage plan, with an interior double chimney at the western gable end and a slate roof'; south front Flemish bond, quarter-round watertable, four-course belt course, flat arches with cut stone keystones, broken-frieze paneled entry with pilasters, round-arched architrave, six-light fanlight and six-panel door, gabled dormers with round-arched upper sash, 12-over-12 sash; kitchen wing door+window front and rear, two chambers above, early-20th-c. one-story frame addition to west (Sec.7 + cont. p.2). Photo p.1: tall brick main with two front dormers and double west chimney, entry at east bay, lower wing west with full front porch and lattice-ended frame addition.

## Match decision

Top candidate exact name 'Brook Ramble', score 55.0, dist 79.4 m to NRHP point but polygon-overlap 1.00, 165.7 m2. Frame u=4deg: main u-2.83..8.09 x v-6.07..5.14 (10.9x11.2 m vs text 8.5x10.1 m), wing u-9.29..-2.83 x v-1.66..5.06 recessed from south front, porch modelled in the recess. Identity confident. Chosen GERS 96dc9244-e66d-4131-ad4f-152e29d4703c v2,
score 55.0, dist 79.4 m, area 165.7 m2,
Overture name 'Brook Ramble', height 6.015430450439453, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
evidence ['polygon-overlap 1.00 of footprint', "name-sim 1.00 'Brook Ramble'"]. NRHP point [-75.7327117216568, 39.401938749026776] (never the anchor).
Anchor = footprint ring vertex-mean (-75.73187007142857, 39.40238527142857), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands and
   documented features; lettering not modelled.

Heights: eave 7.2 m, total 11.2 m. Main eave 7.2 m, ridge 10.3 m, double chimney tops 11.2 m (two-and-a-half story, Photo p.1); wing eave 5.4 m. Overture height 6.02 m below main eave, not used as total.
Uncertainties: One-story frame addition west of wing (Photo p.1) is outside footprint, represented only by porch lattice end panel. Rear fenestration inferred. Caption direction in photo appears inconsistent with south front; text/photo form used.

## Judge reviews

# Judge NJ31 — 92001137 Brook Ramble (separate critical judge, did not sculpt)
Final scores: 3.5/3.5/4.0/3.5/3.0 = 3.5
Verdict: PASS
Largest discrepancy: Main block is modelled 10.9x11.2 m against text c.28x33 ft, and all front windows are round-arched although text gives flat arches except entry/dormers.
footprintProblem: too-big
Justification: Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Massing 3.5 — tall two-and-a-half-story main, recessed lower service wing with front porch, slate gable roof and double west chimney match Photo p.1; oversize plan above, west frame addition only a lattice panel. Openings 3.5 — three-bay side-entry front, two gabled dormers and wing door/window; arch treatment over-regularised as noted. Features 4.0 — pilastered pediment entry with fanlight arch, belt course, watertable, dormers, porch columns/lattice. Materials 3.5 — red-brick palette/texture and slate-gray roof correct in palette, though render reads pale. Footprint 3.0 — polygon-overlap outline roots the house but is larger than text dimensions. Silhouette: dormers/double chimney correct, no spire/finial confusion.
Identity: Confident — exact Overture name 'Brook Ramble', polygon overlap 1.00, dormered brick main plus wing/porch converge.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
