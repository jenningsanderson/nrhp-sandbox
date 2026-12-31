---
nrhp_ref: '07001326'
name: Loup City Township Carnegie Library
state: nebraska
county: sherman
city: Loup City
address: 652 N St.
gers_id: 4c8245f3-5a4e-4ebd-8ced-48575d1544e3
overture_version: 4
status: finished
held_reason: null
lon: -98.96695487
lat: 41.27612025
eave_height_m: 4.9
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001326.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001326.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001326
sculpt: sculpt.py
anchor:
  lon: -98.96695487
  lat: 41.27612025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009721e92ee4bd58c0f89f466b56a34440c295fd04e1bd58c080272d5c56a34440e6f8b2fee0bd58c073e3cc6559a34440f0243328e4bd58c0ea5be67459a344409721e92ee4bd58c0f89f466b56a34440
  bbox:
  - -98.9670522
  - 41.276073
  - -98.9668576
  - 41.2761675
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 27192706-1b02-41a3-a18a-6f9c2ca7877e
  judge_agent: cefcbb11-543d-42ab-805c-49ebe6b5e895
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001326 — Loup City Township Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1917 Neoclassical Revival one-story brick-veneer library, 32x52ft, clay-tile hipped roof, concrete-block foundation, raised basement; facade central entrance under closed pediment with modillions, modillioned eaves, decorative brick quoins/pilasters flanking entrance and at corners; arched entrance opening with 16-light arched window, modern glass door; 1/1 double-hung windows with divided-light transoms, two pairs on main facade flanking entrance over decorative sill rising to cornice, more modest windows other elevations, basement door west. Photos PDF not digitized; text only. Front assumed south long facade (not stated).

## Match decision

Chosen GERS `4c8245f3-5a4e-4ebd-8ced-48575d1544e3` v4, score 90.0, dist 0.0 m,
area 166.4 m², sources Microsoft ML Buildings. score 90.0 point-in-footprint, area 166.4m2, 16.3x10.4m vs documented 15.8x9.8m; margin 67.6 over near-duplicate shifted footprint east (rejected).
Anchor = footprint ring vertex-mean (-98.96695487, 41.27612025), never the NRHP point
(-98.96700385499997, 41.27610330500005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -0.7°,
   model rect u -8.0..8.0, v -5.1..5.1 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Palette wall [0.58, 0.34, 0.27, 1], roof [0.55, 0.32, 0.22, 1], accent [0.22, 0.25, 0.28, 1], texture brick.
Heights eave 4.9 m / total 7.1 m. Eave 4.9m/total 7.1m: 11.5ft reading-room ceiling + raised basement + hipped clay-tile roof; Overture 4.85m approx eave only.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 07001326 Loup City Township Carnegie Library

Scores: 4/3.5/3/3.5/4.5 = 3.7
Verdict: PASS
Largest discrepancy: The closed pediment carried visually by decorative-brick quoins/engaged pilasters is modeled as a projecting gabled portico on freestanding columns with pale full-height trim strips, which overstates the porch and misstates the quoin material.
footprintProblem: none

Independent judge (did not sculpt). Evidence: nomination Section 7 continuation sheet in cache-ne1-2; Photos PDF not digitized (text-only); render of candidate.gltf. South-facing front is an assumption, consistent with the N Street boundary description.

Critique: Massing/roof 4 — one-story rectangular brick block with clay-tile hipped roof and raised-basement height. Openings/bays 3.5 — central arched entrance, two window pairs flanking it stretching toward the cornice, more modest other elevations and west basement door follow the text; divided-light transoms and 16-light arched window are not separately read. Features 3 — pediment, eave band and steps present, but modillions are absent and columns/quoins are as noted above. Materials/color 3.5 — red brick and red-brown clay tile fit; pale trim strips and dark foundation band are less convincing for decorative brick/concrete block. Footprint fit 4.5 — score 90 point-in-footprint, 16.3x10.4 m versus documented 52x32 ft (15.8x9.8 m).

Regression/detail check: Window pairs are regular and symmetrical; no chimney, dormer, statue or signage invented. Detail fix, if iterated, is to remove freestanding columns and render quoins/pilasters in brick with a closed pediment.
