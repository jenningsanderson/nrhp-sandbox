---
nrhp_ref: '77000835'
name: Mickey, Gov. John Hopwood, House
state: nebraska
county: polk
city: Osceola
address: State St.
gers_id: 87f389dd-6db6-4098-841c-45593228674a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; assumptive chosen footprint; near-identical footprint 19.4m
  north plausible alternative, verify identity
lon: -97.5480197
lat: 41.1697701
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000835.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000835.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000835
sculpt: sculpt.py
anchor:
  lon: -97.5480197
  lat: 41.1697701
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008b5af514146358c03a5edca1bc954440853efd0c146358c0953f845db99544409e2d7b6d116358c077f8c66bb9954440a4497375116358c01c171fb0bc9544408b5af514146358c03a5edca1bc954440
  bbox:
  - -97.5481007
  - 41.1697194
  - -97.5479387
  - 41.1698208
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; assumptive chosen footprint; near-identical footprint 19.4m
    north plausible alternative, verify identity
  sculptor_agent: 43eb630e-a45b-4171-8ae2-4ed56d41ab99
  judge_agent: 9aef2fda-54e7-4574-ad8b-9eb0b5d1b088
  fix_agent: 18e3edde-d8ba-47a2-a419-e3ea0a8da74e
  rejudge_agent: 5ee91ae2-8fae-4495-858c-6e7d3881fd33
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000835 — Mickey, Gov. John Hopwood, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: judge HELD (see JUDGE.md); stage-5 fix awaiting separate re-judge.

## Evidence

Section 7 + Photos 1-2 viewed (NE facade; SE facade). Ca.1884 2.5-story frame house, main tee-shaped portion with moderately pitched gable roof and Victorian cresting, rear (south) 1.5-story extension with hipped roof giving cross plan, two one-story lean-to enclosed porches flanking rear extension, ell-shaped porch at main entrance facades, light gray asbestos siding over original wood, three fireplaces (two chimneys visible in photos). Museum grounds contain many moved-in buildings, complicating identity.

## Match decision

Chosen GERS `87f389dd-6db6-4098-841c-45593228674a` v2, score 29.3, dist 10.7 m,
area 148.7 m², sources OpenStreetMap, Microsoft ML Buildings. Nearest candidate (39.4m2, h1.93m, dist 5.0m, score 35.0) explicitly REJECTED as shed/outbuilding, far too small/low for 2.5-story 14-room house. Chosen 148.7m2 rectangle dist 10.7m score 29.3 as nearest defensible house-sized footprint (assumptive, identity_held): a near-identical 148.6m2 footprint 19.4m away to the north is a plausible alternative (museum complex; a secondary web coordinate falls nearer it), so identity must be verified by judge/coordinator before publishing as confirmed.
Anchor = footprint ring vertex-mean (-97.54801970, 41.16977010), never the NRHP point
(-97.54781232899995, 41.16971155500005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.4×11.0 m frame (u at 0.8°),
   roof/massing per nomination and photos (see sculpt.py docstring).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, columns/porch/canopy/signage/chimneys/steps
   as documented; lettering not modelled.
5. Fix round (judge HELD 3.00, unsure-match): tee cross-gable roof added over east portion + gable-end/cross-gable attic windows per Photos 1-2. Largest discrepancy is footprint identity vs near-identical northern twin (148.6 m2, 19.4 m) -- NOT resolvable by geometry; identity_held stands, coordinator/site verification required before any pass. Regression: no other massing/opening changes.

Heights eave 6.4 m / total 9.0 m. Eave 6.4m/ridge 9.0m from 2.5-story form + photo proportion; Overture height 5.97m treated as eave-ish ML estimate.
Palette wall [0.78, 0.79, 0.77], roof [0.3, 0.3, 0.32], accent [0.22, 0.24, 0.27],
texture clapboard, from evidence above. Gaps/inference are flagged in
held_reason, evidence and match decision; unseen elevations follow the
documented rhythm.

## Judge reviews

# Judge — 77000835 Mickey, Gov. John Hopwood, House (independent judge ne1-4, did not sculpt)

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity is unresolved — a near-identical 148.6 m2 house-sized footprint 19.4 m to the north in the museum complex is a plausible alternative to the chosen 148.7 m2 footprint, so this model cannot be published as confirmed on this footprint.
footprintProblem: unsure-match

Evidence checked: nomination Section 7 text and Photos 1-2 in cache-ne1-4 (NE and SE facades), candidate render, sculpt.py/README including identity_held flag.
Critique: The sculpt itself is a reasonable reading — 2.5-story main block, rear 1.5-story hipped extension giving a cross plan, flanking one-story lean-to enclosed porches, ell porch, two chimneys, ridge cresting, light-gray siding. Deductions: the tee-shaped main portion's cross-gable articulation in the photos is reduced to a single gable, gable-end attic windows visible in both photos are missing, and porch form/roofing is generic. Window rhythm is regular with no overlapping complexity; silhouette check: chimneys and cresting present as documented, no invented dormers/signage. The decisive defect is footprint identity, not geometry: chosen candidate scores 29.3 at 10.7 m after correctly rejecting the 39.4 m2 shed, but the northern twin footprint (with a secondary coordinate nearer it) must be resolved by coordinator/site evidence before any pass. Fix round should verify identity first; geometry fixes alone cannot lift the footprint score.

## Re-judge (independent, did not sculpt/fix; stage-5 candidate = stage-5.gltf)
Final scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Footprint identity remains unresolved — near-identical 148.6 m2 house footprint 19.4 m north in the museum complex is a plausible alternative to the chosen 148.7 m2 footprint; geometry fixes cannot confirm identity.
footprintProblem: unsure-match
Critique: Stage-5 tee cross-gable and gable-end/cross-gable attic windows (Photos 1-2) improve massing over stage-3 single gable; rear hipped extension, lean-to porches, ell porch, two chimneys, cresting and light-gray siding retained. Porch form remains generic and some attic/opening proportions are coarse. Regression check vs stage-3: no massing/opening regression, window rhythm regular, no invented dormers/signage; silhouette chimneys/cresting as documented. Held solely on identity/footprint (<3), identity_held stands pending coordinator/site verification.
