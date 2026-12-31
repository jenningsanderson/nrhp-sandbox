---
nrhp_ref: '100003095'
name: Stanton Carnegie Library
state: nebraska
county: stanton
city: Stanton
address: 1009 Jackpine St.
gers_id: 9d59d4e4-a7f5-4978-a88d-1e40643ee87f
overture_version: 4
status: finished
held_reason: null
lon: -97.224705
lat: 41.9511
eave_height_m: 5.4
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003095.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003095.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003095
sculpt: sculpt.py
anchor:
  lon: -97.224705
  lat: 41.9511
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000abe39de85f4e58c0a0e1cd1abcf944400a03e0e95f4e58c07556b032bff94440093c8b39634e58c02158552fbff94440aa1c4938634e58c04ce37217bcf94440abe39de85f4e58c0a0e1cd1abcf94440
  bbox:
  - -97.2248062
  - 41.9510526
  - -97.2246038
  - 41.9511474
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 8d0351b1-88cb-4996-bd97-b90852c20b3d
  judge_agent: 507271b7-0480-4023-9784-72c1aa896311
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100003095 — Stanton Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1915 Prairie School, single story over raised basement, red brick, limestone sills/detailing/belt course above first-floor windows, exposed rafter tails, hipped-ridge asphalt-shingle roof, centered projecting north entrance with limestone pediment inscribed 'C'/'Public Library', glass door+sidelights+transom, three double-hung windows each side of entrance (main + short basement), east/west three windows each level, south window groups + central ground-to-ridge brick chimney + narrow windows, two concrete steps flanked by brick cheek walls. Text Section 7 read; Photos PDF is placeholder, Figures 1-2 in Text viewed.

## Match decision

Chosen score 90.0, dist 0.0 m point-in-footprint, area 175.7 m2, 16.7x10.4 m, Overture height 8.13 m. Margin 89.5 over middle-school footprint.
Chosen GERS `9d59d4e4-a7f5-4978-a88d-1e40643ee87f` v4, score 90.0, dist 0.0 m,
area 175.7 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-97.22470500, 41.95110000), never the NRHP point
(-97.22475299999996, 41.95112800000004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.8×10.5 m bbox on footprint axes (u east, v north),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 5.4 m / total 7.9 m from nomination form, story count and
photo proportion. Wall [0.52, 0.26, 0.2, 1], roof [0.35, 0.32, 0.3, 1], accent [0.85, 0.8, 0.7, 1], texture brick.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm.

## Judge reviews

# Judge — 100003095

Scores: 4/4/4/4/5 = 4.2
Verdict: PASS
Largest discrepancy: entrance pediment is a flat slab and roof is slightly tall/steep versus the Prairie School hipped-ridge profile in Figure 1
footprintProblem: none

Independent judge ne1-0 (did not sculpt). Evidence: Section 7 + Figures 1-2 in Text PDF (Photos PDF placeholder, honestly flagged); render-100003095.png.
Massing/roof: single story over raised basement, wide-eave hipped-ridge roof, projecting north entrance. Openings: three windows each side of entrance at main+basement levels, three per level E/W, south groups and narrow chimney-flanking windows — matches text. Features: limestone belt/sill courses, rafter-tail brackets, pediment slab/disc, cheek walls/steps, ground-to-ridge south chimney. Materials: red brick/limestone/asphalt palette correct. Footprint: point-in, 175.7 m2, margin 89.5.
Regression/detail: openings regular and symmetric; chimney silhouette correct; inscribed pediment lettering omitted, not invented.
