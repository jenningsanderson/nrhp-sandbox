---
nrhp_ref: '98001173'
name: Shoshone Historic District (Boundary Increase)
state: idaho
county: lincoln
city: Shoshone
address: 115 N. Greenwood St.
gers_id: 8b3acc00-5f9d-4a44-a0b5-e10f47b36f0e
overture_version: 2
status: finished
held_reason: null
lon: -114.40615475
lat: 42.936754
eave_height_m: 6.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001173.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001173.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001173
sculpt: sculpt.py
anchor:
  lon: -114.40615475
  lat: 42.936754
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002b155454fd995cc02cf52c08e5774540618a7269fc995cc02a8d98d9e77745409b3a8f8aff995cc082700514ea7745404d83a279009a5cc084d89942e77745402b155454fd995cc02cf52c08e5774540
  bbox:
  - -114.406279
  - 42.936677
  - -114.406031
  - 42.936831
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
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

# 98001173 — Shoshone Historic District (Boundary Increase)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials candidate = candidate). No stage-4: judge gate scores stage 3.
Status held: awaiting independent judge. No judge scores claimed.
Identity confidence: medium-high (address, 8-bay length).

## Evidence (Section 7 read; Photos PDF viewed)

Long two-story rectangular 1905 boarding house at 115 N. Greenwood, short elevation to street, basalt foundation and first-floor rear walls, weatherboard elsewhere, pitched metal roof bracketed by high false-front parapets front and rear, stepped parapet, recessed NE-corner entry with transom, paired 1-over-1 sash on facade, second-story door flanked by 2-over-2 sash, eight-bay side elevations with uniform 2-over-2 sash, 1925 one-story shed addition at centre of north side. Photo shows white false-front block with 8-bay side.

## Match decision

Candidate 9.7m from point, 17.4x10.6m; eight bays at ~2.1m matches 17m length and short street facade, so footprint accepted as this building.
Candidate 8b3acc00-5f9d-4a44-a0b5-e10f47b36f0e v2, score 30.3, dist 9.7m, area 183.0m2, evidence ['dist 9.7m'].
Anchor = footprint ring vertex-mean (-114.40615475, 42.936754), never the NRHP point [-114.40613822199998, 42.936898717000076].

## Model / stages / palette / heights

1. Massing: documented-form block 17.0x8.5m in footprint frame (u at 154.3°), offset (0,0) from anchor; roof form per nomination.
2. Openings/features: doors/plain sash per Section 7/photos; no invented regular grids on unseen faces beyond documented counts.
3. Materials: wall [0.87, 0.86, 0.81, 1], roof [0.35, 0.36, 0.38, 1], dark glazing accent [0.10, 0.14, 0.18, 1], texture clapboard; eave 6.6m / total 8.8m from nomination stories/dimensions and photo proportion.

Gaps: North addition bay count/windows approximated; basalt rear shown as base band. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/4/3.5/4/4 = 3.9
Verdict: PASS
Largest discrepancy: Facade door/window arrangement only approximate vs photo; rear parapet slightly over-tall.
footprintProblem: none
