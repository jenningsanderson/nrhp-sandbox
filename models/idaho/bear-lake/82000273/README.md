---
nrhp_ref: '82000273'
name: Hoffman Barn
state: idaho
county: bear-lake
city: Paris
address: N. 2nd, East
gers_id: 7c0328b6-d761-4150-a734-0e92ca4d6f65
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.3942005
lat: 42.2300835
eave_height_m: 4.2
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000273.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000273.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000273
sculpt: sculpt.py
anchor:
  lon: -111.3942005
  lat: 42.2300835
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000c59ddea39d95bc001a43671721d45400c59ddea39d95bc065355d4f741d4540826f9a3e3bd95bc065355d4f741d4540826f9a3e3bd95bc001a43671721d45400c59ddea39d95bc001a43671721d4540
  bbox:
  - -111.394241
  - 42.230055
  - -111.39416
  - 42.230112
footprint_problem: unsure-match
publishable: false
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000273 — Hoffman Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run). Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Hoffman barn ~25x20ft, horizontal log lower story + diagonally-sided upper loft, no lateral lean-tos, round logs square-notched crowns extending beyond corners, balloon-frame upper level east gable large pentagonal hay opening surmounted by ridgepole extension pulley, ladder attached below, south-wall lower door, 45deg full-length lumber-shingle roof diagonal bracing, hay storage. Photo from southeast.

## Match decision

Nearest candidate score 5.4 dist 34.6m area 42.1m2 6.7x6.3m: dimensions converge closely with documented 25x20ft (7.6x6.1m) and no other candidate within 400m, but distance exceeds assumptive rule: identity unproven, unsure-match, shipped held at documented size in footprint. Chosen GERS `7c0328b6-d761-4150-a734-0e92ca4d6f65` v1, score 5.4,
dist 34.6 m, area 42.1 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.3942005, 42.2300835), never the NRHP point
(-111.39375309999997, 42.229979197000034).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 6.7×6.3 m envelope (u east),
   inset at documented scale where footprint is merged/oversize; roof form
   per nomination (true mansard/gambrel where documented).
2. Openings/features: plain dark sash/shop/door/arch openings proud of wall
   at documented counts and bay rhythm; panelized walls.
3. Refinement: bands/cornices, chimneys seated on roofs, porches/balconies
   grounded on posts/piers, dormers, documented features; no floating
   heights, no lettering, no statue/spire substitution.

Heights eave 4.2 m / total 7.3 m from nomination form,
documented dimensions and photo proportion. Palette wall [0.46, 0.36, 0.26, 1],
roof [0.48, 0.44, 0.4, 1], trim (second tone) [0.64, 0.54, 0.42, 1], dark glazing [0.12, 0.16, 0.2, 1],
texture clapboard; wall material white baseColorFactor with tinted
texture. Gaps: Match distance flagged; diagonal siding approximated by trim upper band. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Independent judge — 82000273

Scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: The diagonally sided upper loft is plain tan and the hay opening is arched rather than large and pentagonal; the footprint 34.6 m away is unproven.
footprintProblem: unsure-match

Nomination/photo: ~25x20 ft barn, horizontal log lower story, diagonally sided upper loft, large pentagonal east hay opening with ridgepole pulley and ladder, south door, 45-degree shingle roof. Model: size, log lower story, ladder, door and steep roof match well, but diagonal siding/pulley are lost and identity rests on size convergence at distance.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.

Fix round (stage-5, awaiting re-judge; scores/verdict above unchanged): hay opening rebuilt large and pentagonal; diagonal siding battens added on all upper-loft faces; pulley block under ridgepole extension. Identity cap remains identity-based. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

Final scores: 4/4/4/3/3 = 3.60
Verdict: HELD
Largest discrepancy: Footprint 34.6 m away is unproven as this barn despite close size convergence.
footprintProblem: unsure-match

Re-judge: large pentagonal hay opening, diagonal loft battens, ladder and pulley under the ridgepole are visible and proportions match the photo; score passes but unsure-match cap holds it.
