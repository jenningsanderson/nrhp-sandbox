---
nrhp_ref: '86002161'
name: Albion Methodist Church
state: idaho
county: cassia
city: Albion
address: 102 North St.
gers_id: 29d9268a-3f5c-465d-8542-aab591c63992
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity/footprint cap per judge (footprint fit 2); see README/JUDGE
lon: -113.57853525
lat: 42.4130148
eave_height_m: 4.3
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002161.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002161.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002161
sculpt: sculpt.py
anchor:
  lon: -113.57853525
  lat: 42.4130148
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bbdb508c07655cc0f2a66ca2e03445408b6ebda607655cc0d8d3b3c5da344540eb4e1ce505655cc0a21c16b4da3445401bbcafca05655cc0bdefce90e0344540bbdb508c07655cc0f2a66ca2e0344540
  bbox:
  - -113.578592
  - 42.4129243
  - -113.5784785
  - 42.4131053
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; identity/footprint cap per judge (footprint fit 2); see README/JUDGE
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002161 — Albion Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: assumptive match (nearest <=25 m); awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1888-89 Albion Methodist Church (later Grange Hall), one-story rectangular original about 30x20 ft, brick common bond with alternating header/stretcher course every sixth, sandstone/lava rock foundation, steep approx. 1-in-1 wood-shingle gable roof, south front one bay outset enclosed gable entry with double doors/transom and blind arch in gable above, wood-frame bell tower straddling roof toward front with scalloped framing and shingled gable roof, bell intact, east/west elevations identical three bays of 2/2 double-hung sash with shallow segmental brick arches and wood sills, 1965 rear addition about 20 ft square concrete block/brick veneer, shallower asphalt-shingle gable, glass brick windows high, extends ~4 ft beyond east wall with paneled door, small concrete block chimney on back wall of original. Photo 1 viewed (south front + east side, bell tower).

## Match decision

Chosen 29d9268a corrected score 19.8, dist 20.2 m, area 174.4 m2, 9.3x20.0 m: width matches 30 ft original+addition composition, depth covers entry+original+rear addition; nearest <=25 m assumptive flagged, margin over next candidate (9.3, 30.7 m).
Chosen GERS `29d9268a-3f5c-465d-8542-aab591c63992` v4, corrected score 19.8, dist 20.2 m,
area 174.4 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-113.57853525, 42.4130148), never the NRHP point
(-113.57823577799996, 42.41302709300004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u=east, v=north),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 4.3 m / total 8.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps: Scalloped tower framing and glass brick simplified; addition extent fitted to footprint depth.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Awaiting independent judge. No judge scores claimed.

## Stage-5 fix (2026-12-30)

Stage-5 fix: original block narrowed to documented width (about 20 ft = 6.1 m wide, 30 ft = 9.1 m deep, steep ~1-in-1 roof, total height corrected to 7.4 m) inset in the 9.3 m-wide outline; 1965 rear addition rebuilt 20 ft square and offset ~4 ft east as documented; side windows now rectangular 2/2 sash under shallow segmental brick arches (blind gable arch retained as documented); bell tower scalloped framing strengthened. Match remains assumptive (corrected 19.8, dist 20.2 m) -- identity not asserted beyond proximity, parcel/address verification still owed.

`rounds/stage-5.gltf` = corrected `candidate.gltf`; awaiting independent re-judge. Held status and judge scores unchanged; no JUDGE.md/index edits.

## Stage-6 fix (2026-12-30)

Stage-6 fix: Gable blind arch rebuilt as an unglazed wall panel inside a trim arch surround (no dark glazing/mullion/sill); bell-tower scalloped framing strengthened with scallop disc rows under the eaves. Identity cap unchanged (assumptive match, verification owed). Regression: documented 20x30 ft original, steep roof, offset 1965 addition and segmental side sash retained.

`rounds/stage-6.gltf` = corrected `candidate.gltf`; awaiting independent re-judge. Held status and judge scores unchanged; no JUDGE.md/index edits.
