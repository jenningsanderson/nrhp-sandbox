---
nrhp_ref: '82000270'
name: Cook, Joseph, House
state: idaho
county: bear-lake
city: Paris
address: 63 W. 2nd, South
gers_id: 5f849bc7-7feb-44de-9ce7-9c5b567d39d3
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.403081
lat: 42.222251
eave_height_m: 4.3
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000270.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000270.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000270
sculpt: sculpt.py
anchor:
  lon: -111.403081
  lat: 42.222251
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e085add9cad95bc04145d5af741c4540eacbd24ecdd95bc04145d5af741c4540eacbd24ecdd95bc0973b33c1701c4540e085add9cad95bc0973b33c1701c4540e085add9cad95bc04145d5af741c4540
  bbox:
  - -111.403156
  - 42.222191
  - -111.403006
  - 42.222311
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

# 82000270 — Cook, Joseph, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run). Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

One-and-half-story buff-brick square-plan house, steep hipped roof short lateral ridge, large gables right front and both sides, inset porch right on doubled squared slender Tuscan columns, transomed entrance left side of porch approx. centered facade, small gabled dormer upper left square-shingle returning eaves two diamond-light casements, diamond lights upper triple window large right gable with wooden sunburst Palladian effect, narrow shiplap gable bed molding, molded frieze, concrete lintels/sills, lozenge lights left front window, porch balustrade/spindle frieze, brick porch pillars, stone basement, iron fence. Photo from northeast.

## Match decision

Point-in-footprint score 90.0 dist 0.0m area 164.0m2 12.4x13.3m square plan converges. Chosen GERS `5f849bc7-7feb-44de-9ce7-9c5b567d39d3` v2, score 90.0,
dist 0.0 m, area 164.0 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.4030810, 42.2222510), never the NRHP point
(-111.40309587499996, 42.22224637100004).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 12.4×13.3 m envelope (u east),
   inset at documented scale where footprint is merged/oversize; roof form
   per nomination (true mansard/gambrel where documented).
2. Openings/features: plain dark sash/shop/door/arch openings proud of wall
   at documented counts and bay rhythm; panelized walls.
3. Refinement: bands/cornices, chimneys seated on roofs, porches/balconies
   grounded on posts/piers, dormers, documented features; no floating
   heights, no lettering, no statue/spire substitution.

Heights eave 4.3 m / total 7.9 m from nomination form,
documented dimensions and photo proportion. Palette wall [0.74, 0.62, 0.46, 1],
roof [0.34, 0.32, 0.3, 1], trim (second tone) [0.92, 0.88, 0.8, 1], dark glazing [0.12, 0.16, 0.2, 1],
texture brick; wall material white baseColorFactor with tinted
texture. Gaps: Front north, porch inset NE; cross-gable extents from photo. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Independent judge — 82000270

Scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: The inset porch on doubled Tuscan columns and the diamond-light triple window in the large front gable are essentially absent.
footprintProblem: none

Nomination/photo: 1.5-story buff-brick square house, steep hipped roof, large front/side gables, inset porch, small gabled dormer, diamond-light triple window with sunburst effect. Model: square brick footprint and hip roof fit, but the block is low, gables read as roof bumps, porch is a token canopy and signature windows are missing.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.

Fix round (stage-5, awaiting re-judge; scores/verdict above unchanged): inset porch rebuilt at documented scale (doubled Tuscan columns on brick pillars, spindle frieze/balustrade, hip porch roof); diamond-light triple window placed in the large front gable with sunburst panels; block raised, side gables walled. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Inset porch remains a small corner unit rather than the full-width porch in the photo.
footprintProblem: none

Re-judge: diamond-light triple window in the large front gable, raised block, walled side gables and columned porch are visible in the point-in square footprint, but porch scale and buff-brick texture remain weak.

Fix round (stage-6, awaiting final re-judge; scores/verdict above unchanged): inset porch extended to full-width photo scale across the front (deck, hip roof, entablature, three doubled Tuscan column pairs on brick pillars, spindle frieze and balustrade both bays, entrance approx. centred); buff brick enriched with coursing bands front and sides. Saved as rounds/stage-6.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

## Final re-judge (stage-6)
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Side gables are blank dormer-like boxes with floating dark roof slabs in front/back views.
footprintProblem: none

Stage-6 verified: porch extends across the front with deck, hip roof, entablature, three doubled Tuscan column pairs on pillars, spindle frieze and balustrade; buff-brick texture (verified in glTF) with coursing bands reads correctly in textured renders. Candidate byte-identical to stage-6 and porch scale is a clear improvement over stage 5, with no new bbox regression.

Massing/openings/features stay 3: steep hip roof and front gable are present, but large side gables have no windows and their roof planes detach as floating rectangles, triple gable window is a dark band without diamond lights/sunburst Palladian effect, dormer has one light instead of two diamond casements, lozenge lights are absent, and side/rear window pairs are invented. Height 8.5 m exceeds 7.9 m total and porch overshoots the square footprint northward, but footprintProblem remains none.
