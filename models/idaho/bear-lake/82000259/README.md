---
nrhp_ref: '82000259'
name: Allred, Ezra, Cottage
state: idaho
county: bear-lake
city: Paris
address: 159 Main St.
gers_id: 2e31a4a6-8f00-4ccf-b679-72f6743f78dc
overture_version: 2
status: finished
held_reason: null
lon: -111.4014235
lat: 42.2303495
eave_height_m: 3.3
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000259.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000259.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000259
sculpt: sculpt.py
anchor:
  lon: -111.4014235
  lat: 42.2303495
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000693524eeb1d95bc03e5b07077b1d4540dcf63deaafd95bc03e5b07077b1d4540dcf63deaafd95bc025cb49287d1d4540693524eeb1d95bc025cb49287d1d4540693524eeb1d95bc03e5b07077b1d4540
  bbox:
  - -111.401485
  - 42.230317
  - -111.401362
  - 42.230382
footprint_problem: one-of-several
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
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

# 82000259 — Allred, Ezra, Cottage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run). Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

1890s squarish hip-and-ridge shiplap frame cottage, Queen Anne detail: square shed-roofed outset porch at left front on milled posts (2 free,2 engaged) with angular spindlework under eaves, transomed entrance, large window right of porch with stained-glass upper light and molded head, large gable above it with octagonal shingles, perforated bargeboards, sunburst/coffer apron, one corbelled brick interior chimney. Granary (square flat-laid 2x4 tiers, batten east door, 45deg N-S gable, corrugated metal, rear lean-to) is a second contributing building not in chosen footprint. Photos: cottage from northeast, granary from northeast.

## Match decision

Chosen top candidate score 37.8 dist 2.2m area 72.8m2 10.1x7.2m = cottage; rejected 155m2 merged block south. Granary footprint not matched, flagged one-of-several, cottage modelled only. Chosen GERS `2e31a4a6-8f00-4ccf-b679-72f6743f78dc` v2, score 37.8,
dist 2.2 m, area 72.8 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.4014235, 42.2303495), never the NRHP point
(-111.40151137499998, 42.23035752700008).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 10.1×7.2 m envelope (u east),
   inset at documented scale where footprint is merged/oversize; roof form
   per nomination (true mansard/gambrel where documented).
2. Openings/features: plain dark sash/shop/door/arch openings proud of wall
   at documented counts and bay rhythm; panelized walls.
3. Refinement: bands/cornices, chimneys seated on roofs, porches/balconies
   grounded on posts/piers, dormers, documented features; no floating
   heights, no lettering, no statue/spire substitution.

Heights eave 3.3 m / total 6.2 m from nomination form,
documented dimensions and photo proportion. Palette wall [0.84, 0.8, 0.7, 1],
roof [0.4, 0.36, 0.32, 1], trim (second tone) [0.94, 0.92, 0.86, 1], dark glazing [0.12, 0.16, 0.2, 1],
texture clapboard; wall material white baseColorFactor with tinted
texture. Gaps: Front taken east to Main St, porch north-left, gable south-right per photo; granary unmodelled. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Independent judge — 82000259

Scores: 3/3/2/4/4 = 3.20
Verdict: HELD
Largest discrepancy: The large front gable above the stained-glass window is reduced to a small dormer and the outset porch to a token entry.
footprintProblem: one-of-several

Nomination/photos: squarish hip-and-ridge shiplap cottage, square outset porch on milled posts with spindlework, large window with stained-glass upper light under a large shingled gable, plus a separate granary. Model: cottage footprint and shiplap colour fit and the granary is honestly omitted, but hip roof dominates, front gable/porch/spindlework are undersized.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.

Fix round (stage-5, awaiting re-judge; scores/verdict above unchanged): large shingled front gable over stained-glass window rebuilt at documented scale; square outset porch deepened with milled posts, spindlework frieze and rails; cottage inset to give porch depth. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

Final scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Separate granary is absent and the stained-glass upper light reads as plain dark glass.
footprintProblem: one-of-several

Re-judge: large shingled front gable over the large window and deepened outset porch with posts/spindlework are visible; cottage fits its footprint, granary omission is one-of-several (not a cap).
