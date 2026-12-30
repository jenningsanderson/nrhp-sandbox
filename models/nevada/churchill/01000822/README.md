---
nrhp_ref: 01000822
name: Douglass, Robert L., House
state: nevada
county: churchill
city: Fallon
address: 10 S. Carson St.
gers_id: 7887a68f-5c33-497d-a036-c46aaa5c42ad
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -118.77668401000001
lat: 39.47464395
eave_height_m: 6.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000822.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000822.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000822
anchor:
  lon: -118.77668401000001
  lat: 39.47464395
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000079043752b6b15dc0ce458d53bebc4340e54d34feb3b15dc004cf1841bebc43404b7265f5b3b15dc06874acf7c0bc4340fec0b057b3b15dc0ebf6a3f2c0bc43408c648f50b3b15dc00119952fc3bc434020a8644ab5b15dc07891ae3ec3bc43400866964eb5b15dc0ccf165fdc1bc434061a8c30ab7b15dc01aebd10ac2bc4340ea46b30db7b15dc01ad76432c1bc434014c9fc48b6b15dc0089a852cc1bc434079043752b6b15dc0ce458d53bebc4340
  bbox:
  - -118.7767977
  - 39.4745561
  - -118.7765695
  - 39.4747084
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: dad77f95-b229-4ed8-a996-1d921db85549
  judge_agent: 1be24238-31fd-4681-a4e1-3f2dd04d081e
  fix_agent: d2bf5ac4-3e97-47d8-92f7-107dda2d757f
  rejudge_agent: 6b31ff8a-535e-4606-81d6-a177a101f680
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000822 — Douglass, Robert L., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending re-judge (stage-4 was the judge gate).

## Evidence

Queen Anne house (1904), 10 S Carson St, Fallon. Evidence: NPS Text Section 7 + Photos pp.1-6 viewed (historic views). 2,605 sq ft, roughly rectangular, primary facade east, free-classic wrap porch around SE corner on six Doric columns, two-story turret NE corner with hexagonal hipped roof+finial and gablets, cross-gabled/hipped complex roof (composition shingle, orig. wood shake), shallow hipped dormer over foyer, 1/1 double-hung lower, cottage windows leaded upper, stained glass south, bull's-eye/three-part gable vents, stucco lower/shingle upper walls, stone foundation, central brick chimney (north chimney replaced by pipe). Cottage Hospital/garage south is a separate contributing building, NOT modelled.

## Match decision

REASSIGNED: top f1c17ab4 (990 m2, point-in, 54x18 m rectangle) rejected as merged lot/complex outline covering house+hospital+garage; chosen 7887a68f (220 m2, 5.7 m, score 34.3) irregular house footprint north of NRHP point, size-convergent with 2,605 sq ft two-story house+porch/turret; rejected 8482cb61 (329 m2 south rectangle) as Cottage Hospital block. Anchor unverified.
Anchor = footprint ring vertex-mean (-118.77668401000001, 39.47464395),
never the NRHP point [-118.77660145699997, 39.47450496600004]. Footprint 219.5 m2,
dist 5.7 m, score 34.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.2 m, total 9.6 m. Eave 6.2/ridge 8.6, turret finial 9.6 m from historic photo proportion (two stories+porch columns); no Overture height (3.45 m ML rejected).
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (judge largest: distorted turret/dormer, slab wrap porch without Doric columns): foyer-dormer argument bug fixed (height 13.3->10.1 m), solid porch walls removed for an open wrap porch with six capitals columns, deck and rails, turret bands/gablets/finial, stucco-lower/shingle-upper break. Reassigned trace still unverified (unsure-match). Regression: plan extents essentially unchanged, openings regular. Pending independent re-judge; still HELD.

## Judge reviews

# Judge review — 01000822 Douglass, Robert L., House

Independent judge (did not sculpt this model), Nevada tranche2-0, stage-3 candidate.
Compared candidate.gltf pipeline render plus depth-buffer re-renders (two
azimuths; painter-sort diagonals and texture-color loss in the pipeline
renderer not scored as model defects; materials scored from sculpt.py
WALL/ROOF/TEXTURE palette) against README evidence, nomination Section 7 /
description text and nomination photos in cache-tranche2-0 (photos not
digitized where README so states), and tranche2-0.json match data.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3.5/3/3/3.5 = 3.30
Verdict: HELD
Largest discrepancy: NE turret roof/gablets and shallow hipped dormer are distorted (dormer reads as roof hole from rear); wrap porch is a flat slab without six Doric columns reading.
footprintProblem: unsure-match

## Assessment
Two-story cross-gabled/hipped Queen Anne massing, turret, regular 1/1 rhythm, bulls-eye vent and chimney present; reassigned 220 m2 trace is size-convergent vs merged lot outline.

## Regression / detail checks
Stage-3 is the first judged round (no prior judged version to regress
against). Window/bay regularity checked in depth-buffer renders: openings
are regular rectangles except where noted above; no irregular overlapping
opening shapes scored. Silhouette details (chimneys, dormers/belfry/cupola/
turret, signage, porch/portico) checked against Section 7/photos;
discrepancies are in Largest discrepancy / fix instructions.

## Fix instructions
Rebuild turret hexagonal hip+finial and dormer, add wrap-porch columns/rail, differentiate stucco lower/shingle upper, verify reassigned trace.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Compared depth-buffer renders of candidate.gltf at two azimuths (candidate verified byte-identical to rounds/stage-5.gltf) against stage-3 geometry/extents, nomination Section 7/description and Photos pp.1-3 in cache-tranche2-0 (08000509 photos not digitized, text-judged), README match evidence, and sculpt.py WALL/ROOF/TEXTURE palette (wall texture color not in render). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/3.5/3.5/3/3 = 3.30
Verdict: HELD
Largest discrepancy: Reassigned footprint trace remains unverified, and against the historic photos the turret is squat/wide with a shallow foyer dormer that barely reads in the complex roof; wrap porch reads on one side rather than wrapping the SE corner, and stucco-lower/shingle-upper is only a belt band/face on two sides.
footprintProblem: unsure-match

Assessment: Open wrap porch with six Doric-capital columns, deck and rails replaces the slab, hexagonal turret with bands/gablets/finial, bull's-eye vent, chimney and regular 1/1 two-story rhythm present; height corrected 13.3 to 10.05 m. Tan clapboard texture is an approximation of stucco/shingle.
Regression/detail check vs stage-3: Openings regular; no dormer-as-hole regression at this height, but dormer silhouette remains weak. Turret cone/finial correct in kind, squat in proportion.
