---
nrhp_ref: '80003266'
name: Tamaha Jail and Ferry Landing
state: oklahoma
county: haskell
city: Stigler
address: NE of Stigler
gers_id: 21b9a1b1-2df9-4c00-98e7-c80bf2ce0947
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: named candidate
  67.6 m from NRHP point, footprint larger than 8x12 ft nomination dims'
lon: -94.9820444
lat: 35.39872245
eave_height_m: 2.6
total_height_m: 2.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003266.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003266.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003266
sculpt: sculpt.py
anchor:
  lon: -94.9820444
  lat: 35.39872245
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000270a24cd9be57c0e3c7f37409b34140f0181efbd9be57c0663046240ab34140252ce054dabe57c07226b73709b34140378364a6d9be57c0f0bd648808b341400270a24cd9be57c0e3c7f37409b34140
  bbox:
  - -94.9820759
  - 35.3986979
  - -94.9820129
  - 35.398747
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: named candidate
    67.6 m from NRHP point, footprint larger than 8x12 ft nomination dims'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003266 — Tamaha Jail and Ferry Landing

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, cache-ok2-4)

Tamaha Jail c.1895: small sandstone-block jail, 8x12 ft, front door, small window left of door, windows on each end; ferry landing has no remaining structures and is not modelled. Photo 2 viewed (front of jail); photo 1 is landing/river.

## Match decision

Chosen GERS `21b9a1b1-2df9-4c00-98e7-c80bf2ce0947` v1, score 13.8, dist 67.6 m,
area 16.3 m², sources OpenStreetMap. nearest candidate 1547ed26 (241.7 m2, 20.2 m) explicitly rejected as far too large for 8x12 ft jail; chosen named 'Tamaha Jail' candidate, 67.6 m, 16.3 m2, 4.4x3.7 m -- name+size convergence, identity_held.
Anchor = footprint ring vertex-mean (-94.98204440, 35.39872245), never the NRHP point
(-94.98144662199996, 35.398322775000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted 4.5×3.7 m on footprint axes
   (u at 148.5°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: parapets/bands, chimneys, porch/canopy/sign bands as documented;
   lettering not modelled.

Heights eave 2.6 m / total 2.95 m from nomination dimensions and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient for this building.

## Stage 5 fix
Addressed judge's largest discrepancy (see JUDGE.md); saved `rounds/stage-5.gltf`, regression-checked vs stage-3 (no added complexity without evidence; footprint/identity caveats unchanged where noted). Awaiting independent re-judge.

## Judge reviews

# Judge review - 80003266 (independent judge, ok2-3/4, separate from sculptor)

Scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: footprint 4.4x3.7m/16.3m2 vs nomination 8x12ft; named candidate 67.6m from NRHP point
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7 + Photos from sculptor cache (cache-ok2-3/cache-ok2-4) vs render of candidate.gltf; README match decision checked. Identity_held / not-digitized flags carried where sculptor recorded them - not upgraded by this judge.

Tiny sandstone-block jail with front door and end window matches photo; ferry landing correctly unmodelled. Identity by name+size convergence after rejecting 242m2 nearest, but plan is ~1.8x nomination area. Regression/detail: simple regular openings, no invented chimney/signage.

## Final re-judge (separate judge, Oklahoma wave2)

Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5; pass bar mean>=3.5, none<3, footprint>=3; identity_held flags not upgraded).
Evidence: README evidence/match + prior JUDGE.md vs fresh render of candidate.gltf (stage-5) and sculpt.py palette. Tiny sandstone jail reads; footprint 16.3m2 vs 8x12ft and named candidate 67.6m away (too-big/identity).
