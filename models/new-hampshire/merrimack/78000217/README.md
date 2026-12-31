---
nrhp_ref: 78000217
name: Hall Memorial Library
state: new-hampshire
county: merrimack
city: Northfield
address: Park St.
gers_id: e969a043-b396-43c1-8000-6d74eeb2a197
overture_version: 2
status: held
lon: -71.592602613
lat: 43.442052893
eave_height_m: 6.0
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000217.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000217.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000217
sculpt: sculpt.py
anchor:
  lon: -71.592602613
  lat: 43.442052893
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000086a42a4f0e551c0d7bdbacf96b84540801cdebdede551c0375c9a1194b8454068d77388eee551c0973cf94f92b8454004b97a04ede551c09ea3440191b84540bdf5ab4aece551c02020048992b84540e7919ad1eae551c03f9b0b1291b845401df0afd4e9e551c07f0e982c93b845403a313553ebe551c0c6cecaac94b845403abe07f9eae551c00171b26895b8454004d31f50ece551c024e5380197b845405d60a0b5ece551c018c7ed3c96b84540d4484be5ede551c035ac4e7397b84540d4d51d8bede551c0a0d2d22698b84540e5ad049cefe551c028deb7109ab8454014b93bc6f0e551c00cb7d7dd97b84540086a42a4f0e551c0d7bdbacf96b84540
  bbox:
  - -71.5928207
  - 43.4419252
  - -71.5923969
  - 43.4422017
publishable: false
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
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
  sculptor_agent: b33a99b8-1099-4ff3-b880-e4c3a750e3f9
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000217 — Hall Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-4 judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Hall Memorial Library 1887 Romanesque: cut-stone foundation, brick, slate roof gable north/hip south, off-center gable-front west projection tripartite stained-glass round arches voussoirs/engaged columns, corner buttresses, patterned brick peak, double-leaf door segmental arch on projection south side, north gable wall dormer, terra-cotta panel, corbelled brick chimney, large round-arched south openings, stone coping/sill, copper cresting. Photo 1 viewed.

## Match decision

Identity: confident. Top e969a043 score39.7 name-sim 1.00 Hall Memorial Library, 25.3m; REJECTED nearer 96be82d9 2389m2 unnamed (school-scale). Confident by exact name.
Chosen GERS `e969a043-b396-43c1-8000-6d74eeb2a197` v2, score 39.7, dist 25.3 m, area 445.6 m².
Anchor = footprint ring vertex-mean (-71.592602613, 43.442052893), never the NRHP point [-71.59294339799999, 43.44183619100005].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof form per nomination (u at -33°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): remodelled as one compact main block in west segment (separate east wing deleted, merged excess left empty) with composite gable-north/hip-south roof; north gable wall dormer, terra-cotta panel, copper ridge cresting, stone sill/coping courses, corbelled chimney and denser regular arched fenestration added.

Heights eave 6.0 m / total 10.5 m from nomination form, stated
dimensions and photo proportion. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient (or text-only where noted).

## Judge reviews

# Judge review — 78000217 Hall Memorial Library
Judge agent: faf2562c-5b61-4729-bcad-e346b41dab20 (separate judge)
Scores: M/O/F/Mat/FP = 2/3/3/4/2 = 2.80
Final scores: 2/3/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Remodel as one compact main block (gable north/hip south) in the correct segment of the outline; do not split hip end into a separate 15.6 m east wing.
footprintProblem: merged
Tripartite round-arched stained-glass projection, buttresses, segmental-arch side door, tall brick chimney and slate roofs capture Romanesque identity.
But nomination describes a single main block with composite gable-north/hip-south roof; model stretches 37.3 m as two large blocks (20 m + 15.6 m wing), far more elongated than photo.
North gable wall dormer, terra-cotta panel, copper cresting and stone coping/sill course missing; front fenestration sparse.
Exact-name match at 25.3 m is credible for identity, but 445.6 m2 outline appears merged and the model fills it uncritically.

## Re-judge after stage 5
Re-judge scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Block is still 18 m elongated in an unverified west segment of the merged outline, with overlapping gable/hip roofs and a blank east end.
footprintProblem: merged
Separate east wing deleted; north gable dormer, terra-cotta panel, copper cresting, stone sill/coping courses, corbelled chimney and denser arched fenestration added.
Composite roof junction is messy in render and chimney rises well above the stated total height. Improvement from prior 2.80, no window-regularity regression, but footprint fit still fails.
