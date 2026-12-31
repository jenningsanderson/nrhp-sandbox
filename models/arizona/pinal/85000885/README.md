---
nrhp_ref: '85000885'
name: Johnson's Grocery Store
state: arizona
county: pinal
city: Casa Grande
address: 301 N. Picacho
gers_id: 30bf4cf6-9bd2-4697-a909-12a931c1f206
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.7512503
lat: 32.87668833
eave_height_m: 4.3
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000885.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000885.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000885
sculpt: sculpt.py
anchor:
  lon: -111.7512503
  lat: 32.87668833
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000062ca767412f05bc0d731aeb838704040d2d8a89814f05bc07d0e87003b704040b903d08316f05bc0ead621ed3570404049f59d5f14f05bc0b03a72a43370404062ca767412f05bc0d731aeb838704040
  bbox:
  - -111.7513742
  - 32.876576
  - -111.7511264
  - 32.8768006
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000885 — Johnson's Grocery Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (nomination text read; Photos PDF viewed, cache-az4-1)

Johnson's Grocery c.1907 adobe commercial, rectangular 1.5-storey gabled roof with basement, corner-oriented modified diagonal entry one pipe column, late L-shaped porch grilled ironwork columns, flat-roofed L addition rear, north facade two openings each paired double-hung, west infilled windows + 3-panel/4-light door, gable-end vents, small high east/west windows.

## Match decision

Chosen GERS `30bf4cf6-9bd2-4697-a909-12a931c1f206` v1, score 90.0, dist 0.0 m,
area 293.6 m², sources OpenStreetMap, USGS Lidar. point-in-footprint score 90, 294m2; modelled block inset within footprint with rear flat addition.
Anchor = footprint ring vertex-mean (-111.75125030, 32.87668833), never the NRHP point
(-111.75130970699996, 32.87669465700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled rect (fractions (0.04, 0.96, 0.04, 0.96) of footprint extents
   (-10.21, 10.21, -7.22, 7.22) m, u at 57.4°), roof form per nomination — cross/hip/gable/flat as documented, not collapsed.
2. Openings/features: bay rhythm, doors/windows on modelled walls only (never footprint bbox),
   porches attached to modelled walls where documented.
3. Refinement: documented chimneys/dormers only, bands/parapets/vigas/buttresses/cupola/belfry
   as evidenced; lettering not modelled.

5. Fix round (stage-5, judge HELD): main block and L porch pulled inside footprint (no roof overshoot), NE corner chamfered with diagonal entry door on the chamfer face and single pipe column, porch fascias/iron columns/grille rails, west infill panel+door, small high side windows on modelled walls.

Palette WALL [0.92, 0.88, 0.79, 1] texture `stucco` (documented material), ROOF [0.4, 0.34, 0.29, 1],
ACCENT [0.32, 0.26, 0.2, 1]. Heights eave 4.3 m / total 6.6 m from nomination
storeys/ceilings and photo proportion. Gaps/inference flagged in held_reason/match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 85000885 (Pinal, Arizona)

Independent judge (did not sculpt); candidate.gltf render compared with nomination text/photos in cache-az4-1.

Scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: modelled block/porch roofs overshoot the 294 m2 footprint and read too large/long for the 1.5-storey grocery; corner diagonal entry is not legible
footprintProblem: too-big

Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Gabled adobe commercial block, paired north windows, small high side windows, gable vents, rear flat L addition and L porch with iron columns are attempted. Porch roof planes protrude beyond walls/footprint, diagonal corner entry with single pipe column is obscured, west infill/door generic. Text PDF not digitized; judged from Photos/inventory + photos.

## Regression / detail check
Regression/detail: paired windows regular; porch silhouette over-complicated/protruding versus evidence; no invented dormers.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix); candidate.gltf (=stage-5) render compared with stage-3 render and nomination text/photos in cache-az4-1. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3.5/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: gabled block still reads hip-like and diagonal corner entry/L porch are on far faces, weakly legible in render
footprintProblem: none

### Critique
Main block/L porch pulled inside 294 m2 footprint (no roof overshoot), NE corner chamfered with diagonal door on chamfer face and single pipe column, porch fascias/iron columns/grille, west infill+door, small high side windows; paired north windows/gable vents present in geometry. Text PDF not digitized.

### Regression / detail check
vs stage-3: porch protrusion/overshoot removed, paired windows regular, no invented dormers; diagonal-entry silhouette still not readable from standard angle.

## Re-judge after stage-5 fix (separate critical judge, not sculptor)

Candidate render (= rounds/stage-5.gltf, byte-identical) compared with nomination Section 7/photos in cache-az4-1 and with stage-3 render for regression. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: diagonal corner entry still not legible in render and gabled block/porch roof mass reads large for the 1.5-storey grocery
footprintProblem: none

Main block and L porch pulled inside the footprint with no roof overshoot, NE corner chamfered with diagonal entry door and single pipe column in geometry, porch fascias/iron columns/grille rails, west infill panel/door and small high side windows on modelled walls. Gabled adobe block, paired windows, gable vents and rear flat L addition match inventory/photos (text PDF not digitized).

Regression/detail: paired windows regular, porch silhouette no longer protrudes beyond footprint, no invented dormers; chamfer/pipe-column detail is present but too small to read, keeping features below a clear pass.
