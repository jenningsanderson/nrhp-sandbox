---
nrhp_ref: '90001218'
name: Lincoln School
state: idaho
county: twin-falls
city: Twin Falls
address: 238 Seventh St.
gers_id: c7ae90cb-8420-405d-9841-ceec60f982ca
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.47526189999999
lat: 42.5619645
eave_height_m: 8.2
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001218.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001218.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001218
sculpt: sculpt.py
anchor:
  lon: -114.47526189999999
  lat: 42.5619645
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000066666666669e5cc0d32ea699ee47454012bef737689e5cc07f6c921ff1474540c53a55be679e5cc066101fd8f1474540020ccb9f6f9e5cc03d9aeac9fc4745408925e5ee739e5cc094f8dc09f6474540a59f70766b9e5cc035d3bd4eea474540dac69fa86c9e5cc0d1419770e84745400bb3d0ce699e5cc056bc9179e4474540a27e17b6669e5cc0ca501553e947454054ad8559689e5cc0f3afe595eb47454066666666669e5cc0d32ea699ee474540
  bbox:
  - -114.475826
  - 42.56166
  - -114.475
  - 42.562402
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001218 — Lincoln School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate). No stage-4.
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1937 two-story red-brick Classical Revival school, flat roof parapet centre of west facade, west five bays (centre terra-cotta entry, tripartite above, flanking five-window sets, blank outer bays with soldier-brick rectangles), north two-story arched entrance flanked by five-window sets each floor, south three bays, one-story east ell with six south windows, terra-cotta pilasters/belt course, tall chimney in photos. 1975 east addition is not the nominated building.

## Match decision

score 90 point-in-footprint but outline 2361m2 merges 1937 school with 1975 east addition; historic block inset in west portion, addition not modelled.
Candidate c7ae90cb-8420-405d-9841-ceec60f982ca v4 score 90.0, dist 0.0m, area 2360.8m2, height 6.626011848449707, evidence ['point-in-footprint', 'dist 0.0m']; score>=34.
Anchor = footprint ring vertex-mean (-114.47526189999999, 42.5619645), never the NRHP point [-114.47522289499994, 42.56168575300006].
Duplicate GERS: none in this tranche for this footprint.
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -43deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch openings at documented counts, bay rhythm
   per Section 7/photos; no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps as
   documented; lettering not modelled.

Heights eave 8.2 m / total 12.6 m from nomination stories/dimensions and photo proportion.
Wall [0.52, 0.26, 0.2, 1], roof [0.3, 0.27, 0.25, 1], accent dark glass, texture brick — documented material colours; wall baseColorFactor over light pattern texture.
Gaps: Merged outline: historic extents inset from text/photos; east facade obscured by 1975 block in nomination. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31)

North arch rebuilt as recessed double door + brick spandrel + multi-pane window inside a brick arch with quoin blocks; five-wide window sets restored at readable spacing, west terra-cotta entry surround/entablature, tripartite window above and flanking first-floor sets added; centre west parapet raised with coping; chimney raised to photo height; one-story ell seated on foundation with parapet/coping and six windows on its long south face; flat roof inset inside parapet (no overhanging slab). Merged 1975-addition outline remains footprintProblem too-big; historic block only is modelled.

footprintProblem: too-big
Status remains HELD pending independent re-judge; stage-3 judge scores in JUDGE.md are unchanged. `rounds/stage-5.gltf` is byte-identical to the no-argument `candidate.gltf`.

## Judge reviews

# 90001218 — Lincoln School — independent judge, stage 3

Independent judge (did not sculpt this model). Rendered rounds/stage-3.gltf at four rotations (az45/135/225/315) and compared against nomination Section 7 text and NPS photos in the tranche cache. No sculpt.py/README edits.

Scores: 3.0/2.5/2.5/3.5/2.5 = 2.8
Verdict: HELD
Largest discrepancy: North two-story arch is one overscaled black glass arch and the west centre parapet/entry composition is missing.
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3; footprint fit capped below 3 for too-big/too-small/unsure-match.

## Assessment

Red-brick two-story block with one-story east ell, blank west outer bays, pilasters and five-window sets are recognisable, but the footprint merges the 1975 east addition so the historic block is inset in an oversize outline (FP capped). Window sets render four-wide, west flanking first-floor sets and terra-cotta entry surround/entablature are absent, centre parapet is missing, north arch has no brick spandrel/door/second-floor window separation, south ell reads as a floating slab, and the tall chimney is a stub. Flat roof slab overhangs without parapet/coping.

## Fix instructions (next round)

- Rebuild north arch as recessed door + brick spandrel + multi-pane window inside a brick arch.
- Restore five-wide window sets, west entry surround, tripartite above and flanking sets; add centre parapet.
- Raise chimney to photo height; seat ell with its six south windows and parapet/coping all round.
- Keep footprintProblem too-big recorded; do not claim the merged outline as the 1937 building.

Final scores: 3.5/3/3/3/2.5 = 3.0
Verdict: HELD
Largest discrepancy: North arch door/window and west terra-cotta entry remain underscaled against the five-window sets; merged 1975 outline caps footprint fit.
footprintProblem: too-big
