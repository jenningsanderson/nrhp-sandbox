---
nrhp_ref: '89002222'
name: Chase County Courthouse
state: nebraska
county: chase
city: Imperial
address: Broadway between 9th and 10th Sts.
gers_id: 80267eb9-59fc-44ad-baec-d5d9db89b85e
overture_version: 2
status: held
held_reason: assumptive/low-margin match, see README
lon: -101.6439514125
lat: 40.5204671875
eave_height_m: 10.5
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002222.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002222.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002222
sculpt: sculpt.py
anchor:
  lon: -101.6439514125
  lat: 40.5204671875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c8c15bd6336959c048c49448a2424440ba66f2cd366959c03687b542a2424440fc276ecb366959c043273a819f42444019ae0e80386959c05b69087d9f424440ef2e617e386959c0d38b35b79d424440e4fca8e1366959c0268a90ba9d424440f01d90df366959c0abd0402c9b424440b6847cd0336959c0bd0d20329b424440c8c15bd6336959c048c49448a2424440
  bbox:
  - -101.6440735
  - 40.5203605
  - -101.6437875
  - 40.5205775
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: assumptive/low-margin match, see README
  sculptor_agent: 8f7d9644-1f9c-4599-9eb8-f3b908dd0a9e
  judge_agent: 0f4302f1-42c9-4618-b3d5-a6311682af88
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89002222 — Chase County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photos 1/3/5: dark brown brick, limestone trim, east pedimented entry pavilion, stone arch/columns, Palladian window, plaque, corner towers, 2-bay front sections, 5-bay sides, raised basement. Flat roof inferred from parapet/photos (asphalt in form).

## Match decision

Chosen GERS `80267eb9-59fc-44ad-baec-d5d9db89b85e` v2. score 29.3, dist 10.7m, area 425.9m2, nearest by far (next 260m); assumptive nearest<=25m on Broadway, identity_held flag. Footprint main block 24.0x15.4m plus centred west rear wing 8.8x6.0m; east entry pavilion protrusion not in ML footprint, modelled from photo.
Anchor = footprint ring vertex-mean (-101.6439514125, 40.5204671875), never the NRHP point [-101.64366265699994, 40.52052899100005].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 90°), roof per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/entry/steps as documented; lettering not modelled.

Heights: eave 10.5/total 12.4m (pavilion) from raised basement + two tall stories in photos; Overture height 7.31m rejected as ML underestimate. Gaps/inference flagged in Evidence/Match above; unseen
elevations follow the documented rhythm. Mapillary not used for form (NPS text/photos sufficient).

## Judge reviews

# Judge — 89002222 Chase County Courthouse (independent judge, did not sculpt)

Evidence: nomination Section 7 + Photos 1/3/5 from cache-ne1-3; candidate.gltf render
(pipeline/render_gltf_png.py; wall texture not shown by renderer, palette judged from sculpt.py).
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/3/4/4 = 3.6
Verdict: PASS
Largest discrepancy: pedimented entry pavilion, corner towers and shallow side pediments are modelled with flat trim caps, losing the stepped/pedimented silhouette that organises the east facade in Photo 1.
footprintProblem: none

Critique: Footprint-rooted main block (24.0x15.4 m, long axis N-S, east front) plus centred
west rear wing matches the Overture outline and Photo 3 side view; east pavilion protrusion
beyond the ML footprint is justified by the photos. Two bays each side of the pavilion, arched
corner-tower windows, 5-bay sides, raised-basement windows on the front, stone plaque band,
columns and steps are all present and regularly spaced. Against that: front windows are taller
and narrower than the squarish glass-block windows in the photos; the pavilion window rows
around the plaque are muddled and the Palladian window is squeezed under the flat cap; the
entry reads as an arched window rather than recessed double doors behind a stone arch with
faceted columns; side basement (jail) windows and the geometric cross-pattern brickwork are
absent. Dark-brown brick with limestone trim bands is the right palette. Match remains
assumptive (identity_held, score 29.3, 10.7 m) but nearest by far and shape-convergent, so
footprint fit is scored on geometry, not identity certainty.

Regression/detail check: window rhythm is regular with no overlapping/irregular openings;
silhouette details checked — no spire/statue confusion, but two roof chimneys are invented
(not documented in Section 7 or visible in photos) and should be removed in any fix round;
signage plaque present as a band, lettering not modelled (acceptable).
