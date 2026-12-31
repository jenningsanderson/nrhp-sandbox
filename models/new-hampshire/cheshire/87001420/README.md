---
nrhp_ref: 87001420
name: Conant Public Library
state: new-hampshire
county: cheshire
city: Winchester
address: Main St.
gers_id: 43061886-2dcd-44ed-be12-ce4fc572d680
overture_version: 3
status: finished
held_reason: null
lon: -72.38366362777778
lat: 42.772508027777775
eave_height_m: 9.0
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001420.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001420.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001420
sculpt: sculpt.py
anchor:
  lon: -72.38366362777778
  lat: 42.772508027777775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001200000010d5ef1d901852c0508fc8d2e2624540638b93b1901852c0f81bedb8e16245405e30b8e68e1852c016dfabb1df624540529ca38e8e1852c05e8b7159e06245403b7ab2518c1852c089ced7d1dd624540e24856348c1852c07df20b0ade624540d66f26a68b1852c0dc42fc68dd624540547d9d8a8a1852c046353685df624540f415a4198b1852c07ba41c27e06245405a23ccfe8a1852c05e8b7159e0624540640dcd2b8d1852c0fd906dcfe262454065b1a8e38c1852c0564c0059e36245405e02a6c28e1852c0eabde776e5624540ec74d65d8f1852c0af91c94ee46245403a854b7d8f1852c0afbfdb72e4624540d4d347e08f1852c0df5d1db6e3624540da626d42901852c0397b0cfbe262454010d5ef1d901852c0508fc8d2e2624540
  bbox:
  - -72.3838314
  - 42.7723819
  - -72.3834559
  - 42.7726277
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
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

# 87001420 — Conant Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; reassigned from oversize top candidate to exact-name footprint; awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Evidence read/viewed: NPS Section 7 (detailed) + Photos 1-2 (Main St facade, west facade with conical tower). Brick Romanesque Revival library 1890: 2.5-story main block, high basement granite base/watertable, gabled-hip slate roof, shallow 2.5-story gabled entry pavilion center NW facade with great semicircular arch, quadruple 2nd-story window, CONANT LIBRARY/1890 blocks (lettering not modelled), paired arched windows side bays; rear hip-roofed stack wing with tall 2-story arches; circular stair tower at south corner, steep conical slate roof, copper finial; buff-brick bands, slot panels, brick dormers NE/SW slopes, tall chimney.

## Match decision

CONFIDENT by name, REASSIGNED: REJECTED top 20a3e7b6 850.6m2 dist2.6m score37.4 unnamed ML merged blob SE of point (oversize, wrong plan). Chosen 43061886 'Conant Public Library' name-sim1.00, 363.3m2, dist40.5m (NRHP point offset SE), outline shows main block+pavilion+stack wing+tower bulge. identity not held: exact-name footprint.
Chosen GERS `43061886-2dcd-44ed-be12-ce4fc572d680` v3, score 25.0, dist 40.5 m, area 363.3 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.38366362777778, 42.772508027777775), never the NRHP point (-72.38382997199994, 42.772082804000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 45°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps as documented; lettering not modelled.

Heights eave 9.0 m / total 12.0 m from nomination form and photo proportion (see sculpt.py SPEC note). Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 87001420 Conant Public Library
Judge agent: 319c4a5d-81fa-4754-8bf3-9c615fc16828
Final scores: 4/4/4/4/4 = 4.0
Verdict: PASS
Largest discrepancy: Refine pavilion quadruple window at second story and add CONANT LIBRARY/1890 blocks if lettering is modelled.
footprintProblem: none
Brick Romanesque Revival main block, gabled-hip slate roof, granite base, central entry pavilion with great arch and rear stack wing match text/photos.
Paired arched side windows, tall stack-wing arches, buff bands and circular south tower with steep conical roof/finial are captured.
Pavilion quadruple window is approximated by wide arch plus small upper arches; dormers/chimney present, lettering omitted.
Exact-name reassigned footprint outline shows main+pavilion+wing+tower, supporting confident identity.
