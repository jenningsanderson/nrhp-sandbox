---
nrhp_ref: '96000310'
name: Hawkins, Dr. M. C., House
state: arkansas
county: ashley
city: Parkdale
address: 4684 AR 8
gers_id: 379ed337-89d0-4fb2-bbe2-e21efc36526c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -91.54830398
lat: 33.1207952
eave_height_m: 6.8
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000310.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000310.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000310
sculpt: sculpt.py
anchor:
  lon: -91.54830398
  lat: 33.1207952
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d613a7a418e356c0f816d68d778f4040b299e89818e356c09b90d618748f4040e95cf69015e356c0f4c13236748f40400dd7b49c15e356c0524832ab778f4040d613a7a418e356c0f816d68d778f4040
  bbox:
  - -91.5483791
  - 33.1207305
  - -91.5481913
  - 33.1208395
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000310 — Hawkins, Dr. M. C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photo plates in Text PDF viewed; separate Photos PDF is a not-digitized placeholder)

1912 Frank Gibb Prairie two-story brick veneer, T plan large rectangular main block hipped roof enclosed overhanging eaves, rear kitchen gable, composition shingles, brick gabled dormers front/rear three four-pane casements concrete lintel boxed eaves returns, no extant chimneys (historic two not modelled). North central entrance porch two brick columns+pilasters flat roof second deck brick posts stick balustrade, 9-pane door sidelights 10-pane transom, large 8/1 windows concrete lintels first, second identical no lintels abutting frieze, double deck doors. East matching porch/deck, sleeping porch wraps south 3+4 6/6, south kitchen end gable exterior brick chimney, west four 6/1 each story. Section 7 read; photo plates in Text (separate Photos placeholder).

## Match decision

Chosen GERS `379ed337-89d0-4fb2-bbe2-e21efc36526c` v4, score 35.9, dist 4.1 m,
area 201.2 m², sources Microsoft ML Buildings. score 35.9, dist 4.1m, area 201.2m2, margin 35.9; 17.5x12.0m fits main block+T; identity confident.
Anchor = footprint ring vertex-mean (-91.54830398, 33.12079520), never the NRHP point [-91.54826916099995, 33.12069507700005].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof form per nomination (see sculpt.py `massing`).
2. Openings/features: bay rhythm, doors/windows, porch/tower/chimneys per Section 7/photos (`openings`).
3. Refinement: rails, dormers, bands, steps, documented silhouette details (`refine`).

Heights eave 6.8 m / total 9.9 m from story count and photo proportion.
Palette WALL [0.55, 0.32, 0.25, 1] ROOF [0.34, 0.32, 0.3, 1] ACCENT [0.2, 0.24, 0.26, 1] texture brick, from documented materials (B/W photos; colour inferred where nomination silent, flagged).
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photo plates were sufficient for form; no signage lettering modelled.

## Judge reviews

# Judge — 96000310 (Ashley County, Arkansas)

Independent judge (ar-ashley-judge), separate from sculptor. Compared candidate.gltf render and sculpt.py/README against nomination Section 7 and photo plates in cache-ashley-a/cache-ashley-b (not-digitized cases noted). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Wall texture is not shown by the flat render script, so materials judged from palette/texture in sculpt.py.

Scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: south sleeping porch reads as a solid dark box and brick gabled dormers lack their three four-pane casements/concrete lintels
footprintProblem: none

Two-storey Prairie brick T-plan, hipped main roof with overhanging eaves, rear kitchen gable/chimney, north/east porch-decks with rails and regular large windows match nomination/photo; footprint fits main+T. Historic chimneys correctly omitted, kitchen chimney retained. Regression/detail: regular window rhythm, dormers present but under-detailed, no signage; sleeping-porch glazing is the silhouette/material error.
