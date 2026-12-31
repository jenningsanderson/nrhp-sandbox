---
nrhp_ref: '82000274'
name: Hoge, Walter, House
state: idaho
county: bear-lake
city: Paris
address: Center and N. 1st, East
gers_id: 32dc8297-f109-45a9-ae35-f595c955cf85
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.398469
lat: 42.2271705
eave_height_m: 3.8
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000274.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000274.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000274
sculpt: sculpt.py
anchor:
  lon: -111.398469
  lat: 42.2271705
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007689eaad81d95bc06090f469151d45407689eaad81d95bc0508d976e121d4540ad32535a7fd95bc0508d976e121d4540ad32535a7fd95bc06090f469151d45407689eaad81d95bc06090f469151d4540
  bbox:
  - -111.39854
  - 42.227125
  - -111.398398
  - 42.227216
footprint_problem: none
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000274 — Hoge, Walter, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run). Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Complex much-revised mansard house T-plan I-proportions: narrow end rectangular main block front left, ell equal height right, main entrance intersection through later outset porch round-arched portals long swept eave, second such porch forward right side ell, elevated concrete deck connecting, brick covered stucco, right-rear hip-roofed square-cabin section connected shed-roofed, smaller hipped 1-story left rear, bracketed/coffered Italianate bay front main block, balcony door double round-arched lights from mansard scroll millwork steep hip-and-ridge cap, gable-headed dormers ell, 2/2 sash downstairs, mansard double eaves paired curvilinear brackets. Photos 3 views.

## Match decision

Point-in-footprint score 90.0 dist 0.0m area 117.7m2 11.7x10.1m; main+ell+rear sections inset inside envelope. Chosen GERS `32dc8297-f109-45a9-ae35-f595c955cf85` v2, score 90.0,
dist 0.0 m, area 117.7 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.3984690, 42.2271705), never the NRHP point
(-111.39840083699994, 42.22712616100006).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 11.7×10.1 m envelope (u east),
   inset at documented scale where footprint is merged/oversize; roof form
   per nomination (true mansard/gambrel where documented).
2. Openings/features: plain dark sash/shop/door/arch openings proud of wall
   at documented counts and bay rhythm; panelized walls.
3. Refinement: bands/cornices, chimneys seated on roofs, porches/balconies
   grounded on posts/piers, dormers, documented features; no floating
   heights, no lettering, no statue/spire substitution.

Heights eave 3.8 m / total 6.8 m from nomination form,
documented dimensions and photo proportion. Palette wall [0.8, 0.74, 0.64, 1],
roof [0.32, 0.3, 0.3, 1], trim (second tone) [0.92, 0.88, 0.8, 1], dark glazing [0.12, 0.16, 0.2, 1],
texture stucco; wall material white baseColorFactor with tinted
texture. Gaps: Front north; rear cabin sections compressed inside footprint, flagged in README. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Independent judge — 82000274

Scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: The mansard main block and ell become shallow hip slabs and the round-arched outset porches/bay are barely legible.
footprintProblem: none

Nomination/photos: complex T-plan mansard house, narrow main block and equal ell, two round-arched outset porches, bracketed Italianate bay, balcony door, gable-headed dormers, rear hip sections. Model: T footprint, dormers, arched door and rear sections are attempted, but mansard form, porches and bay are simplified away and several walls are blank.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.

Fix round (stage-5, awaiting re-judge; scores/verdict above unchanged): main/ell mansards rebuilt as true two-slope profiles; two round-arched outset porches with swept eaves and elevated deck; bracketed Italianate bay protruded; balcony/ell dormers enlarged. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

Final scores: 3/3/4/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Plain tan walls and oversized dark bay glazing simplify the Italianate detail.
footprintProblem: none

Re-judge: main/ell mansards are true two-slope profiles with round-arched outset porches, protruded bracketed bay and enlarged dormers in the point-in footprint; mean remains below pass.

Fix round (stage-6, awaiting final re-judge; scores/verdict above unchanged): bay sheet glazing replaced by three documented 2/2 sash with coffered aprons and cap brackets; stucco walls articulated with water table, floor strings, corner quoins and paired brackets under the mansard eave and on both end walls. Saved as rounds/stage-6.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

## Final re-judge (stage-6)
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Solid arched porch walls and a north-facing front replace the open outset porches seen from the southeast in the photos.
footprintProblem: none

Stage-6 verified: bay now has three 2/2 sash with aprons/brackets and stucco walls have quoins, string courses and paired eave/end brackets; candidate is byte-identical to rounds/stage-6.gltf. Textured z-buffer renders (front/back/ends/plan/iso) show true two-slope mansards, dormers, rear hip sections and tan stucco (white factor x stucco texture), so materials score 4 despite cream blank rear-cabin walls.

Against Section 7/photos the balcony dormer is a single dark light without double round arches/scrollwork/steep cap, porch portals are oversized solid dark arches rather than open porches on a deck, and bay/porches overshoot the 11.7x10.1 m footprint about 1.8 m to the north (bbox 11.84x12.15 m, height 7.1 m vs 6.8 m total). No stage-5 regression in massing, but orientation/porch solidity keep massing, openings and features at 3.
