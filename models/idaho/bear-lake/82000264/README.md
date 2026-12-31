---
nrhp_ref: '82000264'
name: Bishop West Barn
state: idaho
county: bear-lake
city: Paris
address: W. 2nd St.
gers_id: f96c968d-047a-4b84-b4b8-1b3ad324e570
overture_version: 2
status: finished
held_reason: null
lon: -111.4045615
lat: 42.2222835
eave_height_m: 3.8
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000264.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000264.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000264
sculpt: sculpt.py
anchor:
  lon: -111.4045615
  lat: 42.2222835
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000670dde57e5d95bc0e3a430ef711c4540d9cef753e3d95bc0e3a430ef711c4540d9cef753e3d95bc0dc4b1aa3751c4540670dde57e5d95bc0dc4b1aa3751c4540670dde57e5d95bc0e3a430ef711c4540
  bbox:
  - -111.404623
  - 42.222227
  - -111.4045
  - 42.22234
footprint_problem: none
publishable: true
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
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000264 — Bishop West Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run). Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

1880s large Paris-type log barn, two levels, hay loft on log joists under gable roof, lower stalls board floor, batten door east gable lower level, hewn log walls half-dovetail notching on log sills, split-pole/daub chinking, full-length board shingles, frame vertical-sheathing gables, west gable large pentagonal hay opening under peak with braced pulley above, 1-story frame/log lean-to along southern wall. Photo from southwest.

## Match decision

Chosen score 34.1 dist 5.9m area 126.7m2 10.1x12.5m = barn + south lean-to; rejected 285m2 south block. Chosen GERS `f96c968d-047a-4b84-b4b8-1b3ad324e570` v2, score 34.1,
dist 5.9 m, area 126.7 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.4045615, 42.2222835), never the NRHP point
(-111.40442872499995, 42.222241670000074).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 10.1×12.5 m envelope (u east),
   inset at documented scale where footprint is merged/oversize; roof form
   per nomination (true mansard/gambrel where documented).
2. Openings/features: plain dark sash/shop/door/arch openings proud of wall
   at documented counts and bay rhythm; panelized walls.
3. Refinement: bands/cornices, chimneys seated on roofs, porches/balconies
   grounded on posts/piers, dormers, documented features; no floating
   heights, no lettering, no statue/spire substitution.

Heights eave 3.8 m / total 7.4 m from nomination form,
documented dimensions and photo proportion. Palette wall [0.44, 0.34, 0.24, 1],
roof [0.46, 0.42, 0.38, 1], trim (second tone) [0.58, 0.48, 0.36, 1], dark glazing [0.12, 0.16, 0.2, 1],
texture clapboard; wall material white baseColorFactor with tinted
texture. Gaps: Main/lean-to split from text; log coursing via texture/bands. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Independent judge — 82000264

Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: The west gable hay opening is a small arch instead of the large pentagonal opening with braced pulley.
footprintProblem: none

Nomination/photo: large two-level Paris-type log barn, half-dovetail hewn logs, frame gables, batten east door, large pentagonal west hay opening with pulley, south lean-to. Model: log texture, steep gable, lean-to and footprint proportions read correctly; hay opening is undersized and pulley omitted.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.
