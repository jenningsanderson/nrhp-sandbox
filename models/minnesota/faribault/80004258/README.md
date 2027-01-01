---
nrhp_ref: '80004258'
name: Wakefield, James B., House
state: minnesota
county: faribault
city: Blue Earth
address: 405 E. 6th St.
gers_id: ba4ae3d7-5294-48d9-b26f-bbe70c93dd59
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.0977288
lat: 43.6389508
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004258.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004258.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004258
sculpt: sculpt.py
anchor:
  lon: -94.0977288
  lat: 43.6389508
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b0856a943f8657c009a93693cad14540790778d2428657c092301d84cad145409c6a2dcc428657c0be175fb4c7d14540d4e81f8e3f8657c0359078c3c7d14540b0856a943f8657c009a93693cad14540
  bbox:
  - -94.0978285
  - 43.638907
  - -94.0976291
  - 43.6389946
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.2
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004258 — Wakefield, James B., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1868 two-storey brick Italianate L-plan, semicircular-arched windows, two 1-storey full front porches with low truncated hip roofs (side porch enclosed), narrow central door with sidelights+semicircular transom, no brackets. Photo NW perspective viewed.

## Match decision

Chosen GERS `ba4ae3d7-5294-48d9-b26f-bbe70c93dd59` v2, score 27.2, dist 12.8 m,
area 152.2 m², sources OpenStreetMap, Microsoft ML Buildings. nearest 12.8m score27.2 area152m2, assumptive identity_held; school 8319m2 rejected.
Anchor = footprint ring vertex-mean (-94.09772880, 43.63895080), never the NRHP point [-94.09778859199997, 43.638792383000066].

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.6×16.0 m frame (u at 91°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented; lettering not modelled.

Heights eave 6.4 m / total 8.6 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80004258 (mn20j, independent judge, not sculptor)

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: L-plan and two full front porches collapsed into one rectangular hip-roof block with a token porch
footprintProblem: unsure-match

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 text and Photos PDF from cache-mn20, candidate.gltf render (pipeline/render_gltf_png.py), README match decision and sculpt.py palette/features compared. No sculpt.py edits by judge.

Critique: Brick Italianate palette and some arched windows/columns/chimneys present, but semicircular-arched bay rhythm, narrow central door with sidelights/transom, enclosed side porch and truncated-hip porch roofs do not read. Assumptive nearest 12.8m/152m2.

Regression/detail check: stage-3 candidate checked for window regularity/bay rhythm and silhouette details (towers/spires/finials, signage, chimneys, dormers, porches) against nomination/photo; token, floating, misplaced or absent details are counted above, and complexity without evidence was not credited. Unseen elevations follow documented rhythm only where stated in README and were not credited as photo-verified.
