---
nrhp_ref: '82000297'
name: Rich, Landon, House
state: idaho
county: bear-lake
city: Paris
address: W. 1st, South
gers_id: d1ae4960-66d5-4457-8fa4-e08f550c95c7
overture_version: 2
status: finished
held_reason: null
lon: -111.4072025
lat: 42.2251805
eave_height_m: 6.0
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000297.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000297.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000297
sculpt: sculpt.py
anchor:
  lon: -111.4072025
  lat: 42.2251805
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bdc5c37b0eda5bc04852d2c3d01c4540bdc5c37b0eda5bc022e010aad41c4540fd6662ba10da5bc022e010aad41c4540fd6662ba10da5bc04852d2c3d01c4540bdc5c37b0eda5bc04852d2c3d01c4540
  bbox:
  - -111.407271
  - 42.225121
  - -111.407134
  - 42.22524
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000297 — Rich, Landon, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Landon Rich house 1887 W 1st South: two-story stone+frame facing south, T plan gabled two-story lateral block rear ell east-facing intersection porch, squarish frame cabin left front contiguous entered from porch, uncoursed ruddy stone first story banked into hill, weathered shiplap upper applied wooden quoins, symmetrical facade central door flanked 2/2 sash both stories brick segmental arches below molded heads above, two-story cross-facade porch squared posts capitals spindle balustrade patterned brackets, doubled endwall windows. Log/frame barn separate not modelled. Photo front.

## Match decision

Assumptive nearest chosen d1ae4960 v2 score31.2 dist8.8m area149m2 11.3x13.2m; barn on separate footprint not modelled, hence one-of-several; identity also assumptive.
Anchor = footprint ring vertex-mean (-111.4072025, 42.2251805), never the NRHP point
(-111.40705202999999, 42.225069329000064).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 6.0 m / total 7.8 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.8, 0.74, 0.64, 1], roof [0.52, 0.4, 0.32, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Stone lower storey as two-tone roof-mat band (texture on upper shiplap); endwall doubled windows placed west end per footprint compression.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000297

Scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: The uncoursed ruddy stone first story is a flat brown band and the contiguous cabin/rear ell are blank cream blocks.
footprintProblem: one-of-several

South facade matches: two-story T-plan with gabled lateral block, two-story cross-facade porch with posts and spindle balustrade, symmetrical central-door/flanking-sash disposition on both stories, shiplap upper story over stone lower, and squarish cabin at left front. The barn is a separate footprint (one-of-several, not a cap); the chosen outline is the only candidate within hundreds of metres and fills the plan. Lower sash read arched rather than segmental-arched.
