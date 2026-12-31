---
nrhp_ref: 04000487
name: McGee, James and Mary, House
state: arizona
county: pinal
city: Florence
address: 330 E. Butte Ave.
gers_id: 17237bd6-cc6f-4a0d-a2b8-83d8f518c49e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.38353958
lat: 33.03179762
eave_height_m: 3.5
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000487.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000487.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000487
sculpt: sculpt.py
anchor:
  lon: -111.38353958
  lat: 33.03179762
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000adf078a48bd85bc04afe710c12844040ee5234208cd85bc09dfccc0f12844040a675c01a8cd85bc01327f73b14844040ff2a1b318ed85bc0f6df394a1484404076a334408ed85bc0b131af230e8440407ee8ddb389d85bc02e81a5040e844040fb4edda689d85bc04397265b1384404059f21da18bd85bc09190926813844040adf078a48bd85bc04afe710c12844040
  bbox:
  - -111.3836823
  - 33.0316778
  - -111.3834016
  - 33.0318692
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.5
  - 3.5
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

# 04000487 — McGee, James and Mary, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (nomination text read; Photos PDF viewed, cache-az4-1)

1910 one-storey Colonial Revival woodframe cottage, medium-pitched hip roof rolled roofing over scalloped shingles, 7in clapboard, box cornices, pedimented roof vent with raked molding, single+coupled 1/1 windows, transomed doors, 7.5ft wrap porch west+south with 4x4 posts concrete deck no balustrade, east porch infilled board-and-batten with fixed windows, raised ~2ft.

## Match decision

Chosen GERS `17237bd6-cc6f-4a0d-a2b8-83d8f518c49e` v4, score 34.2, dist 5.8 m,
area 486.6 m², sources Microsoft ML Buildings. score 34.2 at 5.8m but 487m2 L footprint is merged/oversize for cottage; modelled house occupies SW portion of footprint only, openings on modelled walls; identity_held merged.
Anchor = footprint ring vertex-mean (-111.38353958, 33.03179762), never the NRHP point
(-111.38339343999996, 33.031626268000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled rect (fractions (0.02, 0.72, 0.02, 0.88) of footprint extents
   (-13.12, 12.8, -13.05, 7.71) m, u at -0.9°), roof form per nomination — cross/hip/gable/flat as documented, not collapsed.
2. Openings/features: bay rhythm, doors/windows on modelled walls only (never footprint bbox),
   porches attached to modelled walls where documented.
3. Refinement: documented chimneys/dormers only, bands/parapets/vigas/buttresses/cupola/belfry
   as evidenced; lettering not modelled.

5. Fix round (stage-5, judge HELD): generic dormer replaced by pedimented louvered roof vent on front hip, east infill as proud board-and-batten panel with windows on its face, west porch posts + porch fascias + raised foundation; merged footprint/identity unchanged.

Palette WALL [0.93, 0.91, 0.85, 1] texture `clapboard` (documented material), ROOF [0.36, 0.33, 0.3, 1],
ACCENT [0.28, 0.3, 0.32, 1]. Heights eave 3.5 m / total 5.6 m from nomination
storeys/ceilings and photo proportion. Gaps/inference flagged in held_reason/match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 04000487 (Pinal, Arizona)

Independent judge (did not sculpt); candidate.gltf render compared with nomination text/photos in cache-az4-1.

Scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: 487 m2 L footprint is merged/oversize; house modelled in SW portion only, so footprint fit/identity remain held
footprintProblem: merged

Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Hip-roof clapboard cottage, raised base, wrap porch with posts, coupled windows and east infill windows are present. Pedimented roof vent becomes a small generic dormer near roof centre; porch roofs are thin sheds and east board-and-batten infill is not differentiated.

## Regression / detail check
Regression/detail: windows regular; vent/dormer silhouette is the main detail error (dormer vs pedimented vent); no invented chimney.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix); candidate.gltf (=stage-5) render compared with stage-3 render and nomination text/photos in cache-az4-1. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: 487 m2 L footprint is merged/oversize; house modelled in SW portion only, footprint fit/identity remain held
footprintProblem: merged

### Critique
East board-and-batten infill now proud panel with windows on its face, west porch posts/fascias and raised foundation added; hip clapboard cottage and coupled windows match. Pedimented louvered vent still reads as a rectangular notch in the hip in render, not a clear pediment.

### Regression / detail check
vs stage-3: generic dormer removed (detail direction correct) but vent silhouette remains ambiguous; windows regular, no invented chimney.

## Re-judge after stage-5 fix (separate critical judge, not sculptor)

Candidate render (= rounds/stage-5.gltf, byte-identical) compared with nomination Section 7/photos in cache-az4-1 and with stage-3 render for regression. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 2.5/3/3.5/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: 487 m2 merged/oversize L footprint with house modelled in SW portion only; stage-5 roof also shows a large triangular notch/hole in the hip
footprintProblem: merged

Pedimented louvered roof vent correctly replaces the generic dormer, east infill is a proud board-and-batten panel with windows, west porch posts/fascias and raised foundation added, matching Section 7 (hip-roof clapboard cottage, wrap porch, coupled windows). But both render views show a conspicuous triangular cut-out in the main hip roof that was not in stage-3.

Regression/detail: vent-vs-dormer silhouette fixed and windows regular, no invented chimney; however the roof notch is unevidenced complexity/geometry damage and offsets the feature gains, so massing/roof drops.
