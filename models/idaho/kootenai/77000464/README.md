---
nrhp_ref: '77000464'
name: St. Stanislaus Kostka Mission
state: idaho
county: kootenai
city: Rathdrum
address: McCartney and 3rd Sts.
gers_id: 58f5f9fe-9f82-42b2-ae6e-6fb3baef7de6
overture_version: 2
status: finished
held_reason: null
footprintProblem: none
identity_confidence: medium-high
lon: -116.895176475
lat: 47.8106679
eave_height_m: 6.0
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000464.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000464.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000464
sculpt: sculpt.py
anchor:
  lon: -116.895176475
  lat: 47.8106679
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009f9ff36448395dc01f3240fdc2e747401b9e5e294b395dc0dc78c1f1c6e747404a33ccbf4c395dc0a13836f1c4e7474004d5f5fa49395dc0e5f1b4fcc0e747409f9ff36448395dc01f3240fdc2e74740
  bbox:
  - -116.8953094
  - 47.810577
  - -116.8950436
  - 47.8107588
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.0
  - 3.5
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

# 77000464 — St. Stanislaus Kostka Mission

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Gothic brick parish church wooden tower, slightly outset centered steeple dominates facade, two quatrefoil windows flank tower + one in clapboard tower, all other openings Gothic arches narrow windows either side vestibule, abbreviated buttresses demarcate six side bays and corners. Photos front northeast, body extends southwest, white tower/spire.

## Match decision

named Saint Stanislaus Catholic Church, outline 18.8x10.4m six-bay church; NRHP point 54m SE locator offset, nearer unnamed outlines lack church name/dims.
Anchor = footprint ring vertex-mean (-116.895176475, 47.810667900), never the NRHP point
(-116.89444621799998, 47.810357192000026). Overture 2026-12-16.0, GERS 58f5f9fe-9f82-42b2-ae6e-6fb3baef7de6 v2,
score 13.3, dist 54.4m, area 181.9m2.
footprintProblem: none. Identity confidence: medium-high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 45deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 6.0 m / total 14.5 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.51, 0.31, 0.23, 1], roof [0.33, 0.31, 0.29, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: quatrefoil plain disc; identity by name+dims. Mapillary not used — nomination text/photos were sufficient.

## Judge reviews

Scores: 3.5/4/3/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: White spire squat/bulbous vs slender photo spire; quatrefoils plain discs
footprintProblem: none
