---
nrhp_ref: '73000759'
name: Haun, T. S., House
state: kansas
county: hodgeman
city: Jetmore
address: Main St.
gers_id: defd1b93-85fc-49b4-ba89-322a39f327ab
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; assumptive dist35.2
lon: -99.89724037777778
lat: 38.08328774444445
eave_height_m: 5.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000759.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000759.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000759
sculpt: sculpt.py
anchor:
  lon: -99.89724037777778
  lat: 38.08328774444445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000cf914bd26bf958c08461c092ab0a4340b0ba1f016df958c08461c092ab0a4340b0ba1f016df958c0bbdc161ba90a4340575bb1bf6cf958c0bbdc161ba90a4340575bb1bf6cf958c06f17f5a4a70a43402864e76d6cf958c06f17f5a4a70a43407bc102f36bf958c0bc1061b2a70a43407bc102f36bf958c0bbdc161ba90a4340cf914bd26bf958c0bbdc161ba90a4340cf914bd26bf958c08461c092ab0a4340
  bbox:
  - -99.8972781
  - 38.0832411
  - -99.8972059
  - 38.083361
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; assumptive dist35.2
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000759 — Haun, T. S., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1879 small two-story hand-hewn yellow limestone house, approx 18ft wide x 25ft deep, simple gable roof (wood then asbestos shingles), plain board cornice, rectangular windows stone sills/lintels, east front (photo): 2 upper windows, door+window below, attached one-story stone wing with large opening, round vents, plaque, small chimney on rear slope. One photo viewed.

## Match decision

Chosen defd1b93 73.9m2 L-shaped 6.3m deep x 13.3m N-S, dist35.2 score4.8, next candidate 161m away. Depth matches 25ft approx, total width = house+attached wing in photo. identity_held: assumptive, dist>25m; nearest by >125m and form convergence. Wing side modelled per footprint L (south lobe) vs photo right-hand wing - flagged gap.
Chosen GERS `defd1b93-85fc-49b4-ba89-322a39f327ab` v1, score 4.8, dist 35.2 m,
area 73.9 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-99.89724037777778, 38.08328774444445), never the NRHP point [-99.89680492799994, 38.08334649900007].

## Model / stages / palette / heights

1. Massing: footprint-rooted block U -3.31..3.02 × V -5.16..8.1 m (u at 0°), roof/tower per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands, chimneys, porch/tower/steps/signage bands as documented; lettering not modelled.

Heights eave 5.6 m / total 8.2 m from nomination/photo proportion.
Palette wall [0.72, 0.62, 0.42, 1], roof [0.42, 0.4, 0.38, 1], accent [0.22, 0.2, 0.18, 1], texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient (photo PDF placeholder noted where applicable).

## Judge reviews

# Judge — 73000759 Haun, T. S., House (independent judge, stage-3 candidate)

Scores: 3/3/2/4/2 = 2.8
Verdict: HELD
Largest discrepancy: The one-story wing is mirrored — in the east-front photo the attached stone wing is on the right (north) of the two-story house, but the model puts the wing lobe south of the main block, and the main block itself is 8.3 m wide (N-S) x 6.3 m deep against the documented ~18 ft (5.5 m) wide x 25 ft (7.6 m) deep.
footprintProblem: complex

Evidence checked: Nomination description (1879 small two-story hand-hewn yellow limestone house, approx. 18 ft wide x 25 ft deep, simple gable roof formerly wood now asbestos shingles, plain board cornice, rectangular windows with stone sills/lintels) and the single east-front photo (2 upper windows, door + window below, attached one-story stone wing with large opening on the right/north, round vents, plaque, small chimney on rear slope); render of candidate.gltf.

Critique: Yellow-limestone walls and gray asbestos-shingle gable roof are the right palette, and the east front opening count (2 up, door + window down) matches the photo. Beyond that the L-footprint allocation drives errors: main-block proportions are effectively swapped versus the documented dimensions, the wing sits on the wrong side, the rear elevation invents a regular 3x2 window grid with no evidence, wing round vents/large opening are approximated as disc/door shapes, the plaque is a dark box, stone sills/lintels are absent, and the chimney sits high/offset on the west slope rather than seated as the small rear-slope chimney in the photo. Match is assumptive (35.2 m, score 4.8, identity_held) — nearest by a wide margin, but footprint fit cannot exceed 2 until wing side and main-block dimensions are reconciled with the L outline.

Regression/detail check: Front windows are regular; no dormers, spire or signage invented. Detail failures are the mirrored wing, invented rear rhythm and floating/offset chimney — complexity beyond the single-photo evidence.

## Re-judge (independent, did not sculpt/fix) — stage-5 absent, candidate = stage-3

Final scores: 3/3/2/4/2 = 2.80
Verdict: HELD
Largest discrepancy: One-story wing mirrored: photo wing is on the right (north) of the east front, model wing lobe is south of the main block, whose 8.3 m N-S x 6.3 m plan also swaps the documented ~18 ft (5.5 m) wide x 25 ft (7.6 m) deep proportions.
footprintProblem: complex

NOTE: no rounds/stage-5.gltf existed and candidate.gltf was byte-identical to rounds/stage-3.gltf at re-judge time (2026-12-31 ~21:18 UTC, checked repeatedly from 21:04 UTC); no stage-5 fix had landed, so this Final verdict re-judges the unchanged stage-3 candidate as-is. If a fix lands later it needs a fresh re-judge superseding this section.

Render + nomination text/single east-front photo cache-ks2-0 (viewed: 2 upper windows, door+window below, wing right with large opening, round vents, plaque). Yellow limestone/gray shingle palette and front opening count right; invented regular rear 3x2 grid, wing vents/opening approximated, plaque a dark box, no stone sills/lintels, chimney offset high on west slope; assumptive match (35.2 m, score 4.8). Regression/detail: front windows regular, no dormers/spire/signage invented; mirrored wing + invented rear rhythm are the defects.
