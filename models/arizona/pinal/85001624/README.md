---
nrhp_ref: '85001624'
name: Day, Judge William T., House
state: arizona
county: pinal
city: Casa Grande
address: 310 W. 1st St.
gers_id: 5e7bbf8b-17b6-4c79-bb56-93d69132ba7b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.75619505
lat: 32.87784235
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001624.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001624.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001624
sculpt: sculpt.py
anchor:
  lon: -111.75619505
  lat: 32.87784235
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000df8ecb1363f05bc02fe296ea5d704040cc176a0366f05bc0fe7f9c3061704040f5030dec67f05bc00669215c5c704040087b6efc64f05bc038cb1b1659704040df8ecb1363f05bc02fe296ea5d704040
  bbox:
  - -111.7563429
  - 32.8777187
  - -111.7560472
  - 32.877966
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001624 — Day, Judge William T., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix round (judge scores in JUDGE.md).

## Evidence

Inventory form in Photos PDF (Text not digitized), photos viewed: one-story adobe Sonoran-origin house modified to Bungalow by veranda three sides + large low sloping hipped roof with dual-vented shed dormer centered front hip, board-and-batten additions infill veranda leaving small front porch, stucco additions northeast to gabled corrugated-metal outstructure, asphalt shingles replacing wood, front door off-center, two three-light aluminum windows each end of veranda additions, irregular wood casements.

Text PDF digitization and photo viewing are stated in the evidence above;
cache-az4-2 holds the fetched PDFs, extracted text and rendered pages.
Mapillary not used — NPS inventory form/photos were sufficient for form,
or identity is flagged held where they were not decisive.

## Match decision

Score 34.2 dist 5.8m area 393.2m2 20.2x19.6m, margin 2.2 over merged block and 3.0 over 123.3m2 rectangle; square footprint read as house+veranda+additions, identity_held small margin.

Chosen GERS `5e7bbf8b-17b6-4c79-bb56-93d69132ba7b` v1, score 34.2,
dist 5.8 m, area 393.2 m², sources OpenStreetMap, USGS Lidar.
Anchor = footprint ring vertex-mean (-111.75619505, 32.87784235), never the NRHP point
(-111.75623820799996, 32.87801794500007).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at -33.4°),
   modelled segment(s) inside the outline where the footprint is merged/complex;
   roof form per evidence, cross-gables kept distinct where documented.
2. Openings/features: doors/windows placed on the modelled wall segments
   named in `sculpt.py` (never bbox), porches attached to their front wall
   with columns/deck/roof legible on the front elevation.
3. Refinement: parapets/bands/pilasters/canopies and only documented
   chimneys/dormers/towers/signage bands; lettering not modelled.

Palette: wall [0.93, 0.87, 0.74, 1] texture `stucco` (documented material,
not generic tan), roof [0.34, 0.32, 0.3, 1], accent [0.2, 0.18, 0.14, 1].
Heights eave 3.4 m / total 5.6 m from stories + photo
proportion. Gaps/inference: unseen elevations follow documented rhythm;
merged/complex/identity uncertainty is flagged in held_reason and match
decision above, not smoothed over.

## Stage 5 fix (az4-2)

Addressed JUDGE.md largest discrepancy: whole mass shrunk to 17x16m house+veranda, low hip modest overhang, dual-vented shed dormer centred front hip, board-batten infill, paired end windows. Walls/openings panelized
(1.5m) and large slabs/roofs segmented so openings on modelled walls read
without shard intersections; regression vs stage-3: no undocumented
features added, documented openings/features retained. Verified no-arg
`uv run python sculpt.py` writes candidate.gltf = rounds/stage-5.gltf.
Awaiting re-judge.

## Judge reviews

# Independent judge — 85001624 (az4-2 Pinal)

Judge did not sculpt this model. Evidence: nomination inventory form / Section 7 text and photo in cache-az4-2, render of candidate.gltf, README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: oversized low hipped roof with huge overhang swallows the veranda, board-and-batten infill and front porch; dormer is a gabled pyramid, not the documented dual-vented shed dormer centred on the front hip
footprintProblem: too-big

## Critique
One-storey mass under a large hipped roof and two small front windows are present, stucco/shingle colours plausible. Three-sided veranda, off-centre front door, paired three-light windows at veranda ends and NE additions/outstructure do not read. Footprint 393.2m2 (score 34.2, margin 2.2, identity_held) read as house+veranda+additions is too big for the documented house and drives the roof scale.

## Regression / detail check
Stage 3 = candidate. Roof massing regressed over openings/features; dormer silhouette detail is wrong type, windows shrunk to slits.

## Re-judge stage-5 (separate critical judge, batch B)

Judge did not sculpt/fix this model. Evidence: nomination Section 7/inventory form + photos from cache-az4-2/cache-az4-3 (Text not digitized where stated in README), candidate.gltf render (= rounds/stage-5.gltf, hash-verified) compared with rounds/stage-3.gltf, README palette/match record. Renderer is tan/texture-blind, so materials scored from palette/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 2/3/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: oversized low hipped roof still swallows the three-sided veranda, board-and-batten infill and small front porch; shed dormer is now low but tiny/offset and NE stucco additions/gabled outstructure do not read
footprintProblem: too-big

### Critique
Stage-5 denser front windows and low shed dormer improve on stage-3, and stucco/asphalt-shingle palette is plausible (renderer texture-blind). But the 393.2 m2 footprint (score 34.2, margin 2.2, identity_held) still drives a roof-dominated mass; off-centre door, paired three-light veranda-end windows and irregular casements are not legible.

### Regression / detail check
Regression/detail: no evidenced feature deleted; dormer type corrected from gabled pyramid toward shed, windows more regular. Wall-wide triangulated grid is unevidenced complexity; no black bands or detached parts, dormer not mangled but underscaled.
