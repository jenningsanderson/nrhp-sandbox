---
nrhp_ref: '82000277'
name: Innes, Thomas, House
state: idaho
county: bear-lake
city: Paris
address: 42 W. 1st St., South
gers_id: c76bdb83-4b6f-4100-bcce-9fd95dadcff2
overture_version: 2
status: finished
held_reason: null
lon: -111.402117
lat: 42.2249685
eave_height_m: 3.7
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000277.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000277.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000277
sculpt: sculpt.py
anchor:
  lon: -111.402117
  lat: 42.2249685
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003b3602f1bad95bc0374f75c8cd1c4540f8dedfa0bdd95bc050abe80fcd1c4540f8dedfa0bdd95bc01024ef1cca1c45403b3602f1bad95bc01024ef1cca1c45403b3602f1bad95bc0374f75c8cd1c4540
  bbox:
  - -111.402199
  - 42.224918
  - -111.402035
  - 42.22503
footprint_problem: none
publishable: true
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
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

# 82000277 — Innes, Thomas, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run). Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Thomas Innes cottage, squarish hip-roofed classical cottage, markedly vertical very steeply hipped flared roof short lateral ridge, front (south) and east elevations perfectly/identically symmetrical centered transomed doors flanked tall sash windows, molded heads all openings, low hipped ell rear left, shiplap siding, pair corbelled brick chimneys rear roof slope. Photo from southeast.

## Match decision

Point-in-footprint score 90.0 dist 0.0m area 150.9m2 13.5x12.4m squarish plan converges. Chosen GERS `c76bdb83-4b6f-4100-bcce-9fd95dadcff2` v2, score 90.0,
dist 0.0 m, area 150.9 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.4021170, 42.2249685), never the NRHP point
(-111.40214364599996, 42.22495158400005).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 13.5×12.4 m envelope (u east),
   inset at documented scale where footprint is merged/oversize; roof form
   per nomination (true mansard/gambrel where documented).
2. Openings/features: plain dark sash/shop/door/arch openings proud of wall
   at documented counts and bay rhythm; panelized walls.
3. Refinement: bands/cornices, chimneys seated on roofs, porches/balconies
   grounded on posts/piers, dormers, documented features; no floating
   heights, no lettering, no statue/spire substitution.

Heights eave 3.7 m / total 7.8 m from nomination form,
documented dimensions and photo proportion. Palette wall [0.88, 0.84, 0.76, 1],
roof [0.36, 0.33, 0.3, 1], trim (second tone) [0.96, 0.93, 0.88, 1], dark glazing [0.12, 0.16, 0.2, 1],
texture clapboard; wall material white baseColorFactor with tinted
texture. Gaps: Rear ell NW inside envelope; flare approximated by steep hip. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Independent judge — 82000277

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: The very steep flared hip pitch is moderated and the paired chimneys are oversized.
footprintProblem: none

Nomination/photo: squarish shiplap classical cottage, markedly vertical steeply hipped flared roof, identical symmetrical south/east elevations with centred transomed doors flanked by tall sash, low rear ell, paired chimneys. Model: symmetrical door/window elevations, hip roof, rear ell, shiplap colour and point-in footprint all match; pitch/chimney scale are the main simplifications.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.
