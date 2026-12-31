---
nrhp_ref: '82000265'
name: Browning Block
state: idaho
county: bear-lake
city: Paris
address: Main and Center Sts.
gers_id: 8fbf19e8-27cd-4fc2-be27-297d16e71d62
overture_version: 2
status: finished
held_reason: null
lon: -111.4013533
lat: 42.226609
eave_height_m: 7.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000265.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000265.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000265
sculpt: sculpt.py
anchor:
  lon: -111.4013533
  lat: 42.226609
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000b613596b0d95bc01c977153031d4540dbdc989eb0d95bc05610035dfb1c454090c18a53add95bc085949f54fb1c4540d787f546add95bc09850c1e1051d45406478ec67b1d95bc068cc24ea051d45404c361e6cb1d95bc01c977153031d45400b613596b0d95bc01c977153031d4540
  bbox:
  - -111.401454
  - 42.22642
  - -111.401201
  - 42.226743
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

# 82000265 — Browning Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run). Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

1905/1917 two-story ell-shaped brick Browning Block, lateral block ~95ft along Main St, ell ~70ft back along Center St, older segmentally-arched north elevation absorbed, parapet built continuous, composite corner bank section most prominent, lower-parapet south section row of shopfronts + 2nd-story offices; red-brown brick Main facade, galvanized iron cornice/frieze bars-and-discs below parapet, bank windows two pairs, ten evenly spaced windows over shopfronts, square heads triple/double outset header courses, end-set brick course under window line, broad brick band over shopfronts, leaded/stained transoms at stair/barbershop, small metal marquees, inset entries canted display windows; Center St older facade: wide bay 3 segmental-arch ground windows outset contrasting heads, 5 square upper windows, belt courses, narrow west bay 2 segmental-arch upper + early-millwork storefront. Photo from northeast.

## Match decision

Point-in-footprint score 90.0 dist 0.0m area 626.6m2 L-shaped 20.9x35.7m = Main lateral + Center ell (95ft/70ft converge). Chosen GERS `8fbf19e8-27cd-4fc2-be27-297d16e71d62` v2, score 90.0,
dist 0.0 m, area 626.6 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.4013533, 42.2266090), never the NRHP point
(-111.40124480799994, 42.226530824000065).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 20.9×35.7 m envelope (u east),
   inset at documented scale where footprint is merged/oversize; roof form
   per nomination (true mansard/gambrel where documented).
2. Openings/features: plain dark sash/shop/door/arch openings proud of wall
   at documented counts and bay rhythm; panelized walls.
3. Refinement: bands/cornices, chimneys seated on roofs, porches/balconies
   grounded on posts/piers, dormers, documented features; no floating
   heights, no lettering, no statue/spire substitution.

Heights eave 7.4 m / total 8.2 m from nomination form,
documented dimensions and photo proportion. Palette wall [0.52, 0.3, 0.22, 1],
roof [0.36, 0.34, 0.32, 1], trim (second tone) [0.78, 0.7, 0.6, 1], dark glazing [0.12, 0.16, 0.2, 1],
texture brick; wall material white baseColorFactor with tinted
texture. Gaps: Bank/shopfront bay split from text/photo; lettering not modelled. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Independent judge — 82000265

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: The composite corner bank section is not distinguished from the shopfront rows and rear elevations are blank.
footprintProblem: none

Nomination/photo: two-story L-shaped brick block, ~95 ft Main lateral and ~70 ft Center ell, corner bank, ten upper windows over shopfronts, segmental-arch Center elevation, cornice/bands, marquees. Model: L plan, parapet, shopfront/upper-window rhythm, arched Center windows and brick palette match the point-in footprint; corner emphasis and iron cornice detail are simplified.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.
