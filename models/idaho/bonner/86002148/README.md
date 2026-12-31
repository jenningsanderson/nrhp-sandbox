---
nrhp_ref: '86002148'
name: Sandpoint Community Hall
state: idaho
county: bonner
city: Sandpoint
address: 204 S. First Ave.
gers_id: 14f75cb6-f833-4103-b4ce-54d0b1e75646
overture_version: 2
status: finished
held_reason: null
lon: -116.54811967142857
lat: 48.27160105714286
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002148.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002148.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002148
sculpt: sculpt.py
anchor:
  lon: -116.54811967142857
  lat: 48.27160105714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000016000000bf396dd715235dc0599aa5aec62248409b745b2217235dc0b29defa7c6224840e23ac61517235dc002052857c2224840909ec7cd15235dc0a801de5dc22248400700d8ca15235dc0260f5542c12248407de882fa16235dc014d2753cc1224840e20cb4f116235dc010d9f62cbe224840c630276813235dc0da4f6b3fbe22484002edb36f13235dc068469ad3c0224840af08feb712235dc05004ccd7c02248408ba548be12235dc0cc33e5f9c222484008f2a26513235dc079358af6c22248403271506713235dc0fb9ddca5c3224840b597231a13235dc0251d8aa7c3224840fc74971f13235dc07d76c075c5224840bb0f406a13235dc054f71274c5224840e48eed6b13235dc0dc645419c6224840e5a892b712235dc0c422861dc62248405605b4be12235dc0e1777874c82248404a6e032d13235dc02239f471c82248403cb775dc15235dc04080b163c8224840bf396dd715235dc0599aa5aec6224840
  bbox:
  - -116.548287
  - 48.2714287
  - -116.5480174
  - 48.2717424
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002148 — Sandpoint Community Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story peeled-tamarack log hall, rectangular plan, two small front (east) ells with lower gables, larger rear ell, five-bay symmetrical facade, centered shallow gabled porch on log posts, semicircular louvered vent in porch pediment, 1/1 sash in groups of three, cobblestone chimney in north wall, 1944 frame south addition under extended main gable. Photo: view from northeast.

## Match decision

Top candidate exact-name 'Sandpoint Community Hall' score 40.1, area 568m2; rejected Bonner County Courthouse footprint across First Ave (score 18.2). Footprint includes ells/addition; historic log core modelled at documented scale inset, south addition demoted as lower clapboard wing. Merged-footprint flag.
Confidence: high (exact name). Candidate score 40.1, dist 24.9m,
area 567.5m2, Overture height 5.895319938659668.
Anchor = footprint ring vertex-mean (-116.54811967142857, 48.27160105714286), never the NRHP point
(-116.54768795799998, 48.27162679200006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 90°,
   see sculpt.py), roof/tower massing per nomination; additions/merged mass
   demoted or inset at documented scale where noted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept plain or minimally fenestrated, no invented grids.
3. Refinement: bands/cornices/parapets, chimneys, porch/balcony/steps,
   crosses/finials as documented; lettering not modelled.

Heights eave 3.4 m / total 5.6 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.34, 0.23, 0.15, 1], roof [0.29, 0.26, 0.23, 1], accent [0.10, 0.14, 0.18, 1], texture log.
Mapillary not used — NPS text/photos were sufficient except where a substitute
source is flagged above.

## Stage-5 fix (2026-12-30)

Five-bay facade made legible: centre door bay with grouped triple 1/1 sash in flanking bays and on both front ells (plain dark sash, wall baseColorFactor); porch rebuilt with seated deck/beam/log posts and enlarged semicircular louvered vent with louver slats; ell/rear roofs lowered and lightened so they no longer merge into one dark mass, 1944 addition light clapboard (trim), chimney seated and capped near documented total. Openings offset from model centre, not merged-envelope centroid.
`rounds/stage-5.gltf` = `candidate.gltf` (sculpt.py no-args). Awaiting independent re-judge; no new scores claimed, JUDGE.md unchanged.

## Stage-6 fix (2026-12-30)

Re-rooted the plan in the footprint geometry (u=north): original log hall
u-10..15.6 with east facade, front ells protruding east at both ends, larger
rear ell west, and the 1944 addition moved to the SOUTH end in log-brown
clapboard painted to match the logs (nomination), not cream trim. Five-bay
facade now reads in elevation: ell triple sash / grouped triple 1/1 sash on a
white trim backing panel / centre porch door with sidelights / grouped triple /
ell triple, plus matching addition group; small rectangular vents in the ell
gables, semicircular louvered vent in the porch pediment, low porch wall with
log posts seated on it, white eave trim separating main/ell/addition roof
planes (ell ridges raised to just below the main ridge per nomination),
cobblestone chimney moved to the north wall. Dark shingle roof against dark
log walls, plain sash with dark glazing.
footprintProblem: one-of-several — merged outline (568 m2) contains hall, ells
and 1944 addition in one footprint; exact-name identity is sound, historic
core is not footprint-true on its own.
`rounds/stage-6.gltf` = `candidate.gltf` (sculpt.py no-args, verified).
Awaiting independent re-judge; no new scores claimed, JUDGE.md unchanged.

## Judge reviews

# Independent judge — stage-3 — 86002148 Sandpoint Community Hall

Method: independent judge (not sculptor); rendered stage-3 in 4 rotations (azimuth 0/90/180/270) and compared with cache-tranche2-2 nomination text/photos sheets (Rialto: placeholder, see below). Wall colour judged from embedded texture average/palette, not the flat-shaded render tan. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see note).

## Scores
- massing/roof: 3
- openings/bays: 2.5
- features: 3
- materials/color: 4
- footprint fit: 3
- mean: 3.1

## Verdict
FAIL

## Largest discrepancy
Five-bay facade, grouped 1/1 sash and semicircular porch vent are not readable; front/rear ell roofs merge into one overscaled dark mass and porch posts float under a minimal canopy.

## footprintProblem
true — Merged footprint (ells+1944 addition, 568 m2): footprint capped at 3. Exact-name match identity is sound; historic core inset is not footprint-true.

## Final — independent re-judge stage-5 (2026-12-30)

Method: independent re-judge (not sculptor); rendered rounds/stage-5.gltf in 4 rotations (azimuth 0/90/180/270), regression-checked against stage-3 renders, compared with cache-tranche2-2 nomination text/photos. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped, Miller/Rialto identity caps applied.

## Final scores
- massing/roof: 3
- openings/bays: 3
- features: 3.5
- materials/color: 4
- footprint fit: 3
- mean: 3.3

## Verdict
FAIL

## Largest discrepancy
Porch/vent and log/1944-addition differentiation improved vs stage-3 with no regression, but the five-bay grouped-sash facade still does not read in rotation and the main/ell roofs remain one overscaled merged mass.

## footprintProblem
true — Merged footprint (ells+1944 addition, 568 m2): footprint capped at 3. Exact-name match identity is sound; historic core inset is not footprint-true.

Final scores: 3.5/3.5/3.5/4/3 = 3.5
Verdict: PASS
Largest discrepancy: Five-bay east facade with grouped sash, ell/porch vents and south 1944 addition now reads with no stage-5 regression, but main/ell/addition roofs still merge into one dark slab in rotation and log texture is flat brown.
footprintProblem: one-of-several
