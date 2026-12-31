---
nrhp_ref: '96001506'
name: Tolleth House
state: idaho
county: ada
city: Meridian
address: 134 E. State Ave.
gers_id: 28e716b9-c922-492d-92ba-19eaef27900c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.3908395
lat: 43.6131655
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001506.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001506.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001506
sculpt: sculpt.py
anchor:
  lon: -116.3908395
  lat: 43.6131655
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000051bea08504195dc04e44bfb67ece454051bea08504195dc0c8444ab379ce4540c37fba8102195dc0c8444ab379ce4540c37fba8102195dc04e44bfb67ece454051bea08504195dc04e44bfb67ece4540
  bbox:
  - -116.390901
  - 43.613089
  - -116.390778
  - 43.613242
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96001506 — Tolleth House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

two-story frame dwelling northwest corner State Avenue and East 2nd, fronts State, irregular compound plan five units thirteen corners, front-facing T plan with one-unit kitchen/porch ell rear, three-and-half units deep, second bay two units with east bay window, shiplap siding, steep cross-gabled roof parallel gables west, one-story rear kitchen gabled, glassed sun porch shed, flared boxed eaves, wrap-around front porch dropped shed roof, chimney ridge near rear, one-over-one sash, two doors at porch ends, east bay with projecting second-floor corners, wide frieze, square tapered porch piers. Photo front/side view; Photos PDF text not digitized.

## Match decision

Chosen 28e716b9 dist14.2 area168m2 16.9x9.9m northwest of NRHP point, consistent with NW-corner address; near-equal 40873d39 east across 2nd rejected, hence unsure-match. Extant 2019/2023 survey listed.
Anchor = footprint ring vertex-mean (-116.3908395, 43.6131655), never the NRHP point
(-116.39063937399999, 43.613010229000054).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 90 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 6.6 m / total 9.8 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.84, 0.8, 0.72, 1], roof [0.4, 0.37, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Compound plan simplified to T+ell; sun porch plain glazing.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 96001506 Tolleth House (stage-3)
Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: East bay window is an oversized dark slab, rear kitchen/sun-porch ell is blank, and shiplap renders olive-grey.
footprintProblem: unsure-match
Evidence: NPS/photo: two-story frame irregular compound five units/thirteen corners, front T plan kitchen/porch ell rear, east bay projecting second-floor corners, shiplap, steep cross-gables parallel west, glassed sun porch, wrap porch dropped shed roof, two porch-end doors, tapered piers. Render: compound cross-gable mass, wrap porch and doors present. Near-equal candidate across 2nd rejected but identity unproven, cap unsure-match. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: five-unit thirteen-corner compound plan is simplified to a T-plus-ell and the east bay is a grouped dark slab
footprintProblem: unsure-match
Candidate verified identical to stage-5 and rendered z-buffered/texture-aware (shiplap mean [0.86,0.83,0.76]) at az45/225 against the NPS photo. Steep cross-gables, wrap porch on tapered piers, rear kitchen/sun-porch ell and east bay are present; the near-equal candidate across 2nd leaves identity unproven, capping footprint fit at 2.
