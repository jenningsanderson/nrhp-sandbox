---
nrhp_ref: '82000276'
name: Hulme, Amos, Barn
state: idaho
county: bear-lake
city: Paris
address: N. 1st, East
gers_id: f8670b05-c989-4bfe-ab61-21d2adda9f16
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.3985335
lat: 42.229843
eave_height_m: 3.5
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000276.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000276.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000276
sculpt: sculpt.py
anchor:
  lon: -111.3985335
  lat: 42.229843
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f37684d382d95bc0593673486a1d45402ff7c95180d95bc0593673486a1d45402ff7c95180d95bc0930035b56c1d4540f37684d382d95bc0930035b56c1d4540f37684d382d95bc0593673486a1d4540
  bbox:
  - -111.39861
  - 42.229806
  - -111.398457
  - 42.22988
footprint_problem: unsure-match
publishable: false
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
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

# 82000276 — Hulme, Amos, Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run). Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Best-preserved modest Paris log barn behind Hulme house: round logs half-dovetail notches, rectangular plan, 1-story log/frame lean-to west side wall, hay door south end under 45deg gable roof to loft on log joists 4 logs below roof edge, board-and-batten roof lumber rafters, frame gables horizontal sheathing, Dutch door south gable diagonal sheathing. Photo from southeast.

## Match decision

Nearest candidate score 19.6 dist 20.4m area 103.2m2 12.6x8.2m = barn+west lean-to envelope; within 25m assumptive but no point-in-footprint: unsure-match flagged. Chosen GERS `f8670b05-c989-4bfe-ab61-21d2adda9f16` v1, score 19.6,
dist 20.4 m, area 103.2 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.3985335, 42.2298430), never the NRHP point
(-111.39823687099994, 42.229963686000076).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 12.6×8.2 m envelope (u east),
   inset at documented scale where footprint is merged/oversize; roof form
   per nomination (true mansard/gambrel where documented).
2. Openings/features: plain dark sash/shop/door/arch openings proud of wall
   at documented counts and bay rhythm; panelized walls.
3. Refinement: bands/cornices, chimneys seated on roofs, porches/balconies
   grounded on posts/piers, dormers, documented features; no floating
   heights, no lettering, no statue/spire substitution.

Heights eave 3.5 m / total 6.9 m from nomination form,
documented dimensions and photo proportion. Palette wall [0.48, 0.38, 0.28, 1],
roof [0.5, 0.46, 0.42, 1], trim (second tone) [0.66, 0.56, 0.44, 1], dark glazing [0.12, 0.16, 0.2, 1],
texture clapboard; wall material white baseColorFactor with tinted
texture. Gaps: Main/lean-to split from text; match flagged. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Independent judge — 82000276

Scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Arched hay openings appear in both gables although the nomination documents the hay door at the south end, and the outline 20.4 m away is unproven.
footprintProblem: unsure-match

Nomination/photo: modest Paris log barn, half-dovetail round logs, west lean-to, south hay door under a 45-degree gable, frame gables, Dutch door. Model: log walls, steep roof, lean-to and proportions read well, but hay openings are duplicated/simplified and there is no point-in-footprint proof.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.

Fix round (stage-5, awaiting re-judge; scores/verdict above unchanged): north hay opening removed (small loft vent only); south hay door rebuilt large pentagonal over Dutch door; notched log ends and log courses. Identity cap remains identity-based. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

Final scores: 4/3/4/4/3 = 3.60
Verdict: HELD
Largest discrepancy: Outline 20.4 m away is unproven as this barn; dark roof loses the light metal roofing in the photo.
footprintProblem: unsure-match

Re-judge: north hay opening removed, large pentagonal south hay door over Dutch door, notched log ends/courses and west lean-to are visible; score passes but unsure-match cap holds it.
