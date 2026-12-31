---
nrhp_ref: 04000486
name: Douglass, James S. Melquides E., House
state: arizona
county: pinal
city: Florence
address: 850 S. Park St.
gers_id: 199adac7-3391-4c0f-a118-b252d1c7c292
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.38299513
lat: 33.02423885
eave_height_m: 3.1
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000486.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000486.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000486
sculpt: sculpt.py
anchor:
  lon: -111.38299513
  lat: 33.02423885
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007b8505f783d85bc088a70d3d18834040ac9cac0782d85bc035a9b23918834040ed5d280582d85bc063635e471c834040f2e615f483d85bc0b661b94a1c8340407b8505f783d85bc088a70d3d18834040
  bbox:
  - -111.3830545
  - 33.0241768
  - -111.3829358
  - 33.0243009
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000486 — Douglass, James S. Melquides E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (nomination text read; Photos PDF viewed, cache-az4-1)

1874 one-storey stuccoed adobe, square plan, medium-pitched hipped galvanized corrugated sheet-metal roof, recessed 10ft porch wrapping north/east/south (summary; description says north/east/west) with 4x4 wood posts, concrete deck, low 16in stuccoed balustrade; symmetrical east front, central 3-panel door flanked by 6/6 windows; porch infill at rear corners.

## Match decision

Chosen GERS `199adac7-3391-4c0f-a118-b252d1c7c292` v4, score 30.0, dist 10.0 m,
area 150.7 m², sources Microsoft ML Buildings. nearest footprint 10.0m score 30.0, margin 12 over larger neighbour; footprint smaller than documented 55x57ft incl. porch, so core+porch compressed to footprint; identity_held.
Anchor = footprint ring vertex-mean (-111.38299513, 33.02423885), never the NRHP point
(-111.38314664599994, 33.024131210000064).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled rect (fractions (0.02, 0.98, 0.02, 0.98) of footprint extents
   (-6.84, 6.84, -5.51, 5.51) m, u at -90.3°), roof form per nomination — cross/hip/gable/flat as documented, not collapsed.
2. Openings/features: bay rhythm, doors/windows on modelled walls only (never footprint bbox),
   porches attached to modelled walls where documented.
3. Refinement: documented chimneys/dormers only, bands/parapets/vigas/buttresses/cupola/belfry
   as evidenced; lettering not modelled.

5. Fix round (stage-5, judge HELD): wrap porch deepened toward documented 10 ft proportion, hip steepened (total 5.4 m) with overhang cut 0.40->0.22 m so roof no longer dominates, balustrade cap, rear-corner infill as differentiated volumes with windows; footprint still smaller than documented 55x57 ft.

Palette WALL [0.89, 0.83, 0.71, 1] texture `stucco` (documented material), ROOF [0.66, 0.67, 0.68, 1],
ACCENT [0.32, 0.25, 0.18, 1]. Heights eave 3.1 m / total 5.4 m from nomination
storeys/ceilings and photo proportion. Gaps/inference flagged in held_reason/match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 04000486 (Pinal, Arizona)

Independent judge (did not sculpt); candidate.gltf render compared with nomination text/photos in cache-az4-1.

Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: footprint 151 m2 is smaller than documented 55x57 ft incl. 10 ft wrap porch, compressing core and porch
footprintProblem: too-small

Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Hipped corrugated roof over recessed wrap porch, posts, low balustrade, symmetrical east front with central door and flanking windows are all modelled. Compression makes roof overhang dominate render and porch depth shallow; rear infill not distinct.

## Regression / detail check
Regression/detail: openings regular and symmetrical; balustrade/posts legible; no invented chimney; roof silhouette too broad/flat relative to photos.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix); candidate.gltf (=stage-5) render compared with stage-3 render and nomination text/photos in cache-az4-1. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: footprint 151 m2 still smaller than documented 55x57 ft incl. 10 ft wrap porch, compressing core and porch
footprintProblem: too-small

### Critique
Wrap porch deepened toward 10 ft proportion, hip steepened with overhang cut so roof no longer dominates, balustrade cap and rear-corner infill volumes added; symmetrical east front, posts and stucco/corrugated palette match.

### Regression / detail check
vs stage-3: roof silhouette less broad/flat, openings regular/symmetrical, balustrade/posts legible, no invented chimney.

## Re-judge after stage-5 fix (separate critical judge, not sculptor)

Candidate render (= rounds/stage-5.gltf, byte-identical) compared with nomination Section 7/photos in cache-az4-1 and with stage-3 render for regression. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: footprint still smaller than documented 55x57 ft incl. 10 ft wrap porch, compressing core and porch
footprintProblem: too-small

Wrap porch deepened toward documented 10 ft proportion, hip steepened with reduced overhang, balustrade cap added, rear-corner infill differentiated with windows. Recessed wrap porch on posts, low balustrade and symmetrical east front match Section 7/photos, though roof plane still dominates the render.

Regression/detail: openings regular/symmetrical, posts/balustrade legible, no invented chimney; no feature deleted. Compression is a footprint limit, not a fix regression.
