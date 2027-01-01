---
nrhp_ref: '88002835'
name: Memorial Library
state: minnesota
county: faribault
city: Blue Earth
address: Sixth St. and Ramsey Ave.
gers_id: 3a8af59a-64ed-4c49-b196-c7289c216dcf
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.0983881
lat: 43.63804597
eave_height_m: 6.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002835.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002835.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002835
sculpt: sculpt.py
anchor:
  lon: -94.0983881
  lat: 43.63804597
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007abda02a4b8657c0a12c7c7dadd14540972c38cd4c8657c0606b0080add14540eb2a93d04c8657c0562b137ea9d14540cebbfb2d4b8657c0032db87aa9d145407abda02a4b8657c0a12c7c7dadd14540
  bbox:
  - -94.0984384
  - 43.6379846
  - -94.0983378
  - 43.6381073
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88002835 — Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1904 Etta C. Ross Memorial Library, 1-storey buff pressed brick raised half-storey, 24x48ft Neo-Classical, concrete foundation stone/terra-cotta trim, symmetrical projecting central entrance, 10 steps, glass doors pilasters arched multilight transom keystone, coupled Ionic columns brick bases pediment bulls-eye MEMORIAL LIBRARY architrave, paired windows each side, belt course, 1938 SE addition, gable roof. Photo looking SE viewed.

## Match decision

Chosen GERS `3a8af59a-64ed-4c49-b196-c7289c216dcf` v2, score 31.4, dist 8.6 m,
area 109.4 m², sources OpenStreetMap, Microsoft ML Buildings. REJECT nearest 60m2 7.3x8.2 too small vs documented 24x48ft=107m2; chosen 109m2 8.1x13.6 at 8.6m size-convergent, identity_held.
Anchor = footprint ring vertex-mean (-94.09838810, 43.63804597), never the NRHP point [-94.09852085599994, 43.63815506600008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.6×8.1 m frame (u at 90°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented; lettering not modelled.

Heights eave 6.8 m / total 9.4 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 88002835 (mn20j, independent judge, not sculptor)

Scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: coupled Ionic-column pedimented portico, raised half-storey and 10-step entrance are tokenised
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 text and Photos PDF from cache-mn20, candidate.gltf render (pipeline/render_gltf_png.py), README match decision and sculpt.py palette/features compared. No sculpt.py edits by judge.

Critique: Buff brick, gable roof and projecting central entrance/pediment are recognisable and 109m2 footprint is size-convergent with documented 24x48ft, but paired windows, arched multilight transom/keystone, bulls-eye, belt course and MEMORIAL LIBRARY architrave are weak/absent. Identity_held in README despite size convergence.

Regression/detail check: stage-3 candidate checked for window regularity/bay rhythm and silhouette details (towers/spires/finials, signage, chimneys, dormers, porches) against nomination/photo; token, floating, misplaced or absent details are counted above, and complexity without evidence was not credited. Unseen elevations follow documented rhythm only where stated in README and were not credited as photo-verified.
