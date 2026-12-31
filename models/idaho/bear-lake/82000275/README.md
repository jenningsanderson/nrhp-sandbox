---
nrhp_ref: '82000275'
name: Hotel Paris
state: idaho
county: bear-lake
city: Paris
address: 7 Main St.
gers_id: 0985f173-a19c-4947-b6e3-9145a1d3ec54
overture_version: 2
status: finished
held_reason: null
lon: -111.4006837
lat: 42.226628
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000275.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000275.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000275
sculpt: sculpt.py
anchor:
  lon: -111.4006837
  lat: 42.226628
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000083dc4598a2d95bc0dd43c2f7fe1c45406b9a779ca2d95bc09293895b051d45407b698a00a7d95bc0c2172653051d45407b698a00a7d95bc00cc85eeffe1c454083dc4598a2d95bc0dd43c2f7fe1c4540
  bbox:
  - -111.400818
  - 42.22653
  - -111.400549
  - 42.226726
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

# 82000275 — Hotel Paris

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run). Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Hotel Paris SE corner Main/Center, approx. square on daylight basement, red brick street sides buff brick segmental-arch south/rear, concrete/wood/metal trim, outset flat-roof porch centered each street side on short block battered wood piers tall concrete-capped brick bases (Main primary, front+side walls, extra brick pillars flanking steps), rough-textured brick basement/first story to continuous concrete sill, smooth above to crested parapeted roofline, mixed fixed/casement/sash windows concrete sills transom lights, truncated pilasters hip-roofed wood/metal caps separating windows, geometric header/inset brick patterns upper, broad flat Prairie-esque metal cornice midway window heads/roofline, metal awning right front. Photo from northwest.

## Match decision

Chosen score 37.4 dist 2.6m area 477.1m2 22.2x21.7m square converges; rejected smaller east blocks (other Main St buildings). Chosen GERS `0985f173-a19c-4947-b6e3-9145a1d3ec54` v2, score 37.4,
dist 2.6 m, area 477.1 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.4006837, 42.2266280), never the NRHP point
(-111.40051831799997, 42.226623431000064).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 22.2×21.7 m envelope (u east),
   inset at documented scale where footprint is merged/oversize; roof form
   per nomination (true mansard/gambrel where documented).
2. Openings/features: plain dark sash/shop/door/arch openings proud of wall
   at documented counts and bay rhythm; panelized walls.
3. Refinement: bands/cornices, chimneys seated on roofs, porches/balconies
   grounded on posts/piers, dormers, documented features; no floating
   heights, no lettering, no statue/spire substitution.

Heights eave 8.6 m / total 9.4 m from nomination form,
documented dimensions and photo proportion. Palette wall [0.56, 0.3, 0.22, 1],
roof [0.38, 0.36, 0.34, 1], trim (second tone) [0.82, 0.74, 0.62, 1], dark glazing [0.12, 0.16, 0.2, 1],
texture brick; wall material white baseColorFactor with tinted
texture. Gaps: Porch/window rhythm from photo/text; basement daylight approximated by plinth band. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Independent judge — 82000275

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: The broad Prairie cornice and crested parapet are reduced to plain bands and the porches lack their battered piers/brick bases.
footprintProblem: none

Nomination/photo: approx. square red-brick hotel on daylight basement, outset flat-roof porches centred on both street sides, pilasters separating mixed windows, geometric brickwork, broad metal cornice. Model: square massing, both porches, pilaster/window rhythm, arched rear windows and brick palette match; cornice/porch pier detail is simplified.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.
