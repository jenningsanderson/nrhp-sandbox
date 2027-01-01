---
nrhp_ref: '74000688'
name: Haralson County Courthouse
state: georgia
county: haralson
city: Buchanan
address: Courthouse Sq.
gers_id: b3d8724d-b8d5-41cb-9bb5-27906896e8db
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -85.18962249
lat: 33.8018488
eave_height_m: 9.0
total_height_m: 33.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000688.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000688.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000688
sculpt: sculpt.py
anchor:
  lon: -85.18962249
  lat: 33.8018488
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000023ff8293234c55c0ed6c23f9a5e6404088aa4ebd244c55c07cf9f8dfa5e64040643090b1244c55c0c4f3ad6aa4e64040056d72f8244c55c0b2b6ce64a4e64040a63627e5244c55c012b1d2eea1e6404094861a85244c55c0e32c36f7a1e6404005cc327a244c55c0315aec9ba0e64040fa23b149234c55c0378dedb5a0e640403be52c47234c55c0ccf09f6ea0e64040c630ccae204c55c0c014d4a6a0e64040846f50b1204c55c078aa8dfba0e64040ded4f6651f4c55c0a85c3c17a1e64040554d10751f4c55c018265305a3e6404013865c04214c55c04177eee2a2e640400d987620214c55c09f2b007ca6e64040e23d0796234c55c0fe052747a6e6404023ff8293234c55c0ed6c23f9a5e64040
  bbox:
  - -85.1897565
  - 33.801771
  - -85.1894164
  - 33.8019557
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8fa42212-29d3-46ac-97c3-1d34dafa0a16
  judge_agent: 378a1bf2-2a64-4333-8c3f-c5490d86ba0e
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000688 — Haralson County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, judged), `stage-5.gltf`
(= candidate, judge fix round). Status held: awaiting re-judge.

5. Judge j-ga2 3/3/3/3/4=3.2 HELD (tower squat vs documented ~110ft). Stage-5 fix: tower raised to 33.5m total with paired belfry arches, distinct clock stage, steep spire, finial removed (weathervane lost), bell-shaped turret dome, first-story front windows two-over-two rectangles. Awaiting re-judge.

## Evidence

1891-92 Haralson County Courthouse, Bruce & Morgan, Queen Anne, brick, multi-hipped roofs, two towers above two-story main portion: square bell/clock turret with terracotta/brickwork, small coloured panes, long vertical windows, stone foundation; round turret on other front corner. First story two-over-two windows + arched front entrance; second story round-arched multi-coloured stained-glass windows. Dimensions 64x92ft; newspaper says large corner tower about 110ft. Photo 1 viewed (front facade looking west): square clock tower left (south), conical round turret right (north), arched entrance, tall arched windows, stone base.

## Match decision

Chosen b3d8724d score 103.8 point-in-footprint, dist 0.0m, area 460.8m2, height 6.55m, OSM name Buchanan-Haralson County Public Library (reuse of courthouse), margin 102.8. 64ft front = 19.5m north-south matches footprint width; east tower protrusion in outline used for square tower.
Anchor = footprint ring vertex-mean (-85.18962249, 33.80184880), never the NRHP
point (-85.18974886599995, 33.80181977500007).

## Model / stages / palette / heights

1. Massing rooted in the footprint outline/sub-blocks per evidence.
2. Openings/features: bay rhythm, doors, windows per Section 7/photos.
3. Refinement: bands, porch/towers/chimneys/signage bands as documented;
   lettering not modelled.
Heights eave 9.0 m / total 33.5 m. Palette wall
[0.48, 0.27, 0.22, 1], roof [0.3, 0.3, 0.34, 1], accent [0.82, 0.78, 0.68, 1], texture
brick. Gaps/inference: Tower total 33.5m per documented ~110ft (stage-5; earlier 27m photo-proportion model superseded); stained glass/coloured panes as pale accent; interior courtroom not modelled; identity confident.
Mapillary not used.

## Judge reviews

# Judge — 74000688 Haralson County Courthouse (independent judge j-ga2)

Scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: The square clock tower is far too squat — total height modelled 27.0 m against the documented large corner tower about 110 ft (33.5 m), with a plain pyramid cap instead of the photo's tall spire, clock stage and paired belfry arches.
footprintProblem: none

Evidence: Nomination Section 7 (1891-92 Bruce & Morgan Queen Anne brick courthouse, multi-hipped roofs, square bell/clock turret with terracotta/brickwork, small coloured panes, long vertical windows, stone foundation, round turret on the other front corner, first-story two-over-two windows and arched entrance, second-story round-arched stained-glass windows, 64x92 ft, corner tower about 110 ft, weathervane lost) and Photo 1 viewed (front facade looking west: tall clock tower left, bell-shaped round-turret dome right with glazed bay, arched entrance, tall arched windows, stone base); Photo 2 is the caption form only. Render viewed (cache-ga2/judge-j-ga2/render-74000688.png).

Critique: Massing/roof 3 — main block, square tower and round turret are all present and correctly placed, but tower proportions, the slab-like main hip and the pointed cone (photo: bell-shaped dome) flatten the Queen Anne silhouette. Openings/bays 3 — arched entrance, arched upper windows, tower long window/belfry pairs and clock discs are coded; lower windows are arched where the text says two-over-two, clock discs are partly buried by the pyramid base, and the turret's glazed bay reads as three tall strips. Features 3 — stone foundation, bands and clocks present; a finial is modelled although the nomination says the weathervane was lost, and terracotta/stained-glass detail is only pale accent. Materials/color 3 — brick/stone/dark roof palette is right; coloured panes and terracotta are not differentiated. Footprint fit 4 — point-in-footprint, name-supported reuse match (score 103.8, 460.8 m2), 64 ft front matches footprint width and the tower protrusion is used; turret projection is minor.

Regression/detail check: Window rhythm stays regular; silhouette detail fails on tower height/spire, turret dome shape and the reinstated finial. Fix round: raise tower toward the documented 110 ft with a distinct clock/belfry stage and steeper spire, reshape the turret cap to a bell dome with a glazed bay, make first-story windows two-over-two rectangles, and remove or justify the finial.

## Re-judge — rj-ga2 (separate agent, stage-5 candidate = stage-5.gltf, hash-verified)

Final scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: Total tower height now reaches the documented ~110 ft, but 13 m of it is a plain pyramid spire and the clock discs/paired belfry arches do not read in the render, while the round turret cap is a tiered wedding-cake cone rather than the photo's bell-shaped dome with glazed bay.
footprintProblem: none

Evidence: Re-read Section 7 in cache-ga2 (1891-92 Bruce & Morgan Queen Anne brick courthouse, multi-hipped roofs, square bell/clock turret, small coloured panes, long vertical windows, stone foundation, round turret on other front corner, first-story two-over-two windows and arched entrance, second-story round-arched stained-glass windows, 64x92 ft, corner tower about 110 ft, weathervane lost) and viewed Photo 1 (tall clock tower, bell-shaped round-turret dome with glazed bay, arched entrance, tall arched windows, stone base). Fresh render cache-ga2/rj-ga2/render-74000688.png viewed; candidate.gltf md5 matches rounds/stage-5.gltf.
Critique: Massing/roof 3 — main block, square tower and round turret correctly placed and tower total is now 33.5 m, but spire/shaft allocation is wrong and the main hip remains slab-like without the photo's gabled dormer massing. Openings/bays 3 — first-story rectangles and upper arches are coded regularly; front entrance, turret glazed bay and clock discs do not read in the render, belfry pairs are small mid-tower slits. Features 3 — stone foundation, bands and distinct clock/belfry levels are attempted and the finial/weathervane is correctly removed; terracotta/stained glass remain pale accent only. Materials/color 3 — brick/stone/dark roof palette right; coloured panes/terracotta not differentiated. Footprint fit 4 — point-in-footprint, name-supported match, 64 ft front and tower protrusion used; turret projection minor.
Regression/detail check: Window rhythm stays regular and no finial was reinstated; silhouette detail fails on spire proportion, illegible clock/belfry stage and tiered turret dome. Next fix: shorten/reprofile the spire with a legible clock stage and paired belfry below it, reshape turret to a single bell dome, and make entrance/glazed bay render.
