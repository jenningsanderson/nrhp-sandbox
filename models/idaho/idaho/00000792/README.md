---
nrhp_ref: 00000792
name: Gold Point Mill
state: idaho
county: idaho
city: Elk City
address: Forest Service Rd. 222
gers_id: 9de383c1-804a-4be6-9957-5d9af4ed3181
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.3935828
lat: 45.7820809
eave_height_m: 6.8
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000792.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000792.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000792
sculpt: sculpt.py
anchor:
  lon: -115.3935828
  lat: 45.7820809
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000995a006432d95cc01c2d62331be446406bf9dc642fd95cc0828879fb18e44640b9c7d2872ed95cc06926ce401be44640e728f68631d95cc003cbb6781de44640995a006432d95cc01c2d62331be44640
  bbox:
  - -115.3937006
  - 45.7820124
  - -115.393465
  - 45.7821494
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000792 — Gold Point Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate). No stage-4.
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1936 shed-roofed rectangular mill ~25x75ft on hillside, balloon frame vertical-board rough-cut siding, log rafters, top west coarse-ore-bin roof ~6ft higher and not framed in, slanting ore bin on heavy timbers, log-post foundation, east elevation two 5ft window openings, south five windows + two doors (ball-mill door ~10x18ft), north square/horizontal windows + west door, boarded openings no glass. Photos looking north, hopper, jawbreaker level, bottom shaker level.

## Match decision

score 90 point-in-footprint but outline 139.4m2 / 16.0m long vs documented 22.9m; model rooted in outline at outline length, flagged too-small, stepped shed massing per text/photos.
Candidate 9de383c1-804a-4be6-9957-5d9af4ed3181 v4 score 90.0, dist 0.0m, area 139.4m2, height 1.449181318283081, evidence ['point-in-footprint', 'dist 0.0m']; score>=34.
Anchor = footprint ring vertex-mean (-115.3935828, 45.7820809), never the NRHP point [-115.39350255499994, 45.78204140300005].
Duplicate GERS: none in this tranche for this footprint.
footprintProblem: too-small

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -27.8deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch openings at documented counts, bay rhythm
   per Section 7/photos; no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps as
   documented; lettering not modelled.

Heights eave 6.8 m / total 10.0 m from nomination stories/dimensions and photo proportion.
Wall [0.42, 0.34, 0.26, 1], roof [0.36, 0.32, 0.28, 1], accent dark glass, texture clapboard — documented material colours; wall baseColorFactor over light pattern texture.
Gaps: Outline shorter than documented length; interior machinery/trestle (lost) not modelled; hillside levels compressed to flat datum. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Massing lengthened to documented 75 ft in three stepped hillside sections with the west coarse-ore-bin roof about 6 ft higher than the main shed roof; slanting ore bin on heavy dark timbers; short dark log posts on rock/concrete footings with the building seated on the hillside, no cream stilts; shed roof planes single untwisted quads per section; boarded openings modelled as boards, east windows separated, ball-mill opening a plain boarded door. Outline remains footprintProblem too-small.

footprintProblem: too-small
Status remains HELD pending independent re-judge; stage-3 judge scores in JUDGE.md are unchanged. `rounds/stage-5.gltf` is byte-identical to the no-argument `candidate.gltf`.

## Judge reviews

# 00000792 — Gold Point Mill — independent judge, stage 3

Independent judge (did not sculpt this model). Rendered rounds/stage-3.gltf at four rotations (az45/135/225/315) and compared against nomination Section 7 text and NPS photos in the tranche cache. No sculpt.py/README edits.

Scores: 2.0/2.0/2.0/3.0/2.0 = 2.2
Verdict: HELD
Largest discrepancy: Mill is squat and floating on tall cream stilts instead of a long stepped hillside shed-roof building.
footprintProblem: too-small

Rubric order: massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3; footprint fit capped below 3 for too-big/too-small/unsure-match.

## Assessment

Documented 25x75 ft mill is rooted in a 16 m outline, so proportions are compressed (FP capped). Shed roof planes warp/twist, west coarse-ore-bin roof step and slanting ore bin on heavy timbers do not read, log-post foundation becomes tall thin cream stilts lifting the building off the ground, boarded openings are dark glass grids, the 10x18 ft ball-mill door is a glazed grid wall, and east two 5 ft windows merge into one 2x2 grid. Dark vertical-board colour is the main correct note.

## Fix instructions (next round)

- Lengthen/step massing toward documented 75 ft with west ore-bin roof ~6 ft higher, even if footprint stays flagged too-small.
- Short dark log posts on rock/concrete, building seated on hillside; untwist shed roof planes.
- Boarded openings as boards, not glass; separate east windows; ball-mill opening as plain boarded door.

Final scores: 3/3/2.5/3/2.5 = 2.8
Verdict: HELD
Largest discrepancy: Slanting ore bin on heavy timbers does not read and the west end still stands on tall stilts; outline is shorter than the documented 75 ft mill.
footprintProblem: too-small
