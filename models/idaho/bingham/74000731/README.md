---
nrhp_ref: '74000731'
name: Blackfoot Railway Depot
state: idaho
county: bingham
city: Blackfoot
address: Main St., NW
gers_id: 7f0f5619-677e-4eb7-9298-1e700fa75ee7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.343684633
lat: 43.189564817
eave_height_m: 4.3
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000731.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000731.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000731
sculpt: sculpt.py
anchor:
  lon: -112.343684633
  lat: 43.189564817
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000009032a77fa155cc02f3201bf46984540b46e2821fd155cc06fe70cd649984540427c60c7ff155cc03c1405fa4498454018b8978fff155cc078746db94498454028bbf48a02165cc0216f5e413f984540a713bf1800165cc03a19c16b3c98454009032a77fa155cc02f3201bf46984540
  bbox:
  - -112.3439052
  - 43.1893439
  - -112.3434122
  - 43.1897533
footprint_problem: too-big
publishable: false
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

# 74000731 — Blackfoot Railway Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1913 Blackfoot Railway Depot, bungalow style, approx 42x132ft, rusticated stone with lighter quoins, stone band under wide overhanging eaves, small gabled ell projecting track side with keystone-pattern lintels, stone finials/name block in gable, double-hung sash, oak double doors. Photo viewed looking west: long low stone depot, hipped/gabled roof, projecting gabled bay left-of-centre, chimney. Modelled at documented 40.2x12.8m inset within merged museum footprint, additions demoted.

## Match decision

Nearest candidate 11.1m, named 'Idaho Potato Museum' (the depot's present use), area 717.9m2 vs documented 514m2 — merged/addition footprint, flagged. Score 28.9 below 34 but nearest <=25m on Main St NW with identity convergence (assumptive). Rejected Blackfoot Library name-sim candidate 161m away.
Match confidence: medium-high assumptive (nearest, present-use name). Chosen GERS 7f0f5619-677e-4eb7-9298-1e700fa75ee7 v2, score 28.9, dist 11.1m, area 717.9m2, evidence ['dist 11.1m'].
Anchor = footprint ring vertex-mean (-112.343684633, 43.189564817), never the NRHP point [-112.34377656199996, 43.18924426400008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 40.2x12.8 m model on footprint axes (u at 51.3°, centre offset -0.4,-2.3 m from anchor; front facade -v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; unseen faces kept plain/sparse, no invented regular grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 4.3 m / total 7.0 m from nomination form, documented dimensions and photo proportion.
Wall [0.48, 0.4, 0.34, 1], roof [0.38, 0.34, 0.3, 1], accent [0.85, 0.78, 0.64, 1], texture ashlar.
Gaps: interior/rear details from text only where photos do not show them. Mapillary not used — NPS/SHPO text+photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. rusticated stone texture, alternating quoins, stone band, gabled track ell with name block, finials, bracket frieze, platform; merged-footprint inset cap honest. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (stage-5 rejudge HELD)

Merged-inset hip roof slab reduced (lower, narrower overhang); complete sash rhythm either side of gabled ell and across rear; platform seated against wall/ell with edge course (was detached); name block and finials enlarged, finials seated on reduced roof. Plain sash/openings only (no X/star muntins), documented materials, floating elements seated, merged/complex models kept inset at documented scale, facade orientation as documented; FOOTPRINTS/anchor unchanged. Stage-6 = candidate, verified no-arg run; `rounds/stage-6.gltf` is the candidate copy.

## Judge reviews

# Judge review — 74000731 Blackfoot Railway Depot

Independent judge, stage-3 model (`rounds/stage-3.gltf`) rendered in 4 rotations and compared with nomination Section 7 and cached photos. Scores are massing/openings/features/materials/footprint-fit, each /5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

Scores: 3/2/2/2/2 = 2.2
Verdict: HELD
Largest discrepancy: Long slab-hip block with sparse X openings; rusticated stone, quoins, stone band, gabled track-side ell, finials and name block missing
footprintProblem: merged

Documented 42x132ft depot inset in a 717.9m2 merged museum footprint, so footprint fit is capped despite documented-scale modelling. Photo shows low stone depot with projecting gabled bay left of centre and wide eaves; render reads as plain beige warehouse.

Final scores: 3/2/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: Stone colour/quoins/band/gabled ell improved vs stage-3, but overscaled slab-hip roof, sparse sash, token name block/finials and detached-looking platform; merged museum footprint inset
footprintProblem: merged

Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Sash rhythm either side of gabled ell and seated platform improved vs stage-5, but roof still overscaled slab, ell/finials/name block token, documented depot inset in merged museum footprint
footprintProblem: merged
