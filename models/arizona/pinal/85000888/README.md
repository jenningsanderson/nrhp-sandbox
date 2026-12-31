---
nrhp_ref: '85000888'
name: Lehmberg, Dr. H. B., House
state: arizona
county: pinal
city: Casa Grande
address: 929 N. Lehmberg
gers_id: 9b5b7f3f-ca2d-42e5-a88b-3a5c7de8c666
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.74364015
lat: 32.88294728
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000888.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000888.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000888
sculpt: sculpt.py
anchor:
  lon: -111.74364015
  lat: 32.88294728
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d736209d95ef5bc03728ab3308714040581d39d299ef5bc0c6b4801a0871404088a1d5c999ef5bc016a6ef35047140408962f20698ef5bc010a10040047140404da665ff97ef5bc0d694bfd600714040965e9b8d95ef5bc0b84d02e500714040d736209d95ef5bc03728ab3308714040
  bbox:
  - -111.7437635
  - 32.8828381
  - -111.743503
  - 32.8830628
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000888 — Lehmberg, Dr. H. B., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix round (judge scores in JUDGE.md).

## Evidence

Inventory form in Photos PDF (Text not digitized), photo looking southwest viewed (palms obscure): single-story irregular adobe Spanish Colonial Revival, red tile intersecting gables, stucco, rectangular casements with wood lintels, square southeast tower with pyramidal roof, open-eaved flat wood porch northeast, Pueblo Revival flat-roof parapet addition + flat garage north, large central Mexican adobe fireplace/stucco chimney.

Text PDF digitization and photo viewing are stated in the evidence above;
cache-az4-2 holds the fetched PDFs, extracted text and rendered pages.
Mapillary not used — NPS inventory form/photos were sufficient for form,
or identity is flagged held where they were not decisive.

## Match decision

Point-in-footprint score 90.0, area 476.0m2, L-shaped 24.7x24.0m, margin 69.4; footprint includes north addition/garage, modelled as distinct masses inside outline.

Chosen GERS `9b5b7f3f-ca2d-42e5-a88b-3a5c7de8c666` v1, score 90.0,
dist 0.0 m, area 476.0 m², sources OpenStreetMap, USGS Lidar.
Anchor = footprint ring vertex-mean (-111.74364015, 32.88294728), never the NRHP point
(-111.74366631299995, 32.883054784000024).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at -89.2°),
   modelled segment(s) inside the outline where the footprint is merged/complex;
   roof form per evidence, cross-gables kept distinct where documented.
2. Openings/features: doors/windows placed on the modelled wall segments
   named in `sculpt.py` (never bbox), porches attached to their front wall
   with columns/deck/roof legible on the front elevation.
3. Refinement: parapets/bands/pilasters/canopies and only documented
   chimneys/dormers/towers/signage bands; lettering not modelled.

Palette: wall [0.94, 0.89, 0.78, 1] texture `stucco` (documented material,
not generic tan), roof [0.62, 0.26, 0.17, 1], accent [0.2, 0.16, 0.12, 1].
Heights eave 3.6 m / total 5.6 m from stories + photo
proportion. Gaps/inference: unseen elevations follow documented rhythm;
merged/complex/identity uncertainty is flagged in held_reason and match
decision above, not smoothed over.

## Stage 5 fix (az4-2)

Addressed JUDGE.md largest discrepancy: cross-gables valley-clipped/panelled, flat porch/addition roofs panelled strips, tower casements all faces, door clear of windows. Walls/openings panelized
(1.5m) and large slabs/roofs segmented so openings on modelled walls read
without shard intersections; regression vs stage-3: no undocumented
features added, documented openings/features retained. Verified no-arg
`uv run python sculpt.py` writes candidate.gltf = rounds/stage-5.gltf.
Awaiting re-judge.

## Judge reviews

# Independent judge — 85000888 (az4-2 Pinal)

Judge did not sculpt this model. Evidence: nomination inventory form / Section 7 text and photo in cache-az4-2, render of candidate.gltf, README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/2/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: intersecting red-tile gables overlap with holes and stray planes instead of clean Spanish Colonial Revival roof intersections
footprintProblem: complex

## Critique
Square SE tower with pyramidal cap, central stucco chimney, red tile and stucco palette, and flat-roof north addition/garage masses are recognisable. Casements with wood lintels and the NE open-eaved porch are sparse/hidden, walls are largely blank, and roof planes cut through each other. Footprint is point-in (score 90) but L-shaped 476m2 including additions/garage, modelled as sub-masses.

## Regression / detail check
Stage 3 = candidate. Materials stage improved tile/stucco reading; openings remain irregular/sparse and roof complexity was added without clean intersections — complexity without legibility.

## Re-judge — stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination Section 7 / inventory form and Photos PDF from cache (cache-az4-0 for 02000xxx, cache-az4-2 for 8500xxxx), candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered with pipeline/render_gltf_png.py plus multi-angle check, compared with rounds/stage-3.gltf. Renderer is tan/texture-blind; materials scored from sculpt.py palette/README. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3/3/4/3 = 3.30
Verdict: HELD
Largest discrepancy: intersecting red-tile gables still show valley gaps/stray white planes; NE porch and casement lintels are sparse
footprintProblem: complex

### Critique
Single-storey irregular adobe Spanish Colonial Revival mass with intersecting red-tile gables, square SE tower with pyramidal roof, central stucco chimney, flat Pueblo parapet addition/garage and open-eaved NE porch. Red tile/stucco palette is strong. Tower casements and door are clearer, but roof intersections and blank walls keep it below pass; footprint is L-shaped 476 m2 including additions/garage.

### Regression / detail check
Regression vs stage-3: valley-clipping/paneling improved intersections without deleting documented masses; panel grid and bowtie windows remain. Detail check: tower/chimney silhouette correct, no invented dormer/signage.
