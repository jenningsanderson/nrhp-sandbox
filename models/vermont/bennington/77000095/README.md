---
nrhp_ref: '77000095'
name: Hildene
state: vermont
county: Bennington
city: Manchester
address: 820 Hildene Rd.
gers_id: 44b6de93-3116-4f98-98c2-4cbe1fd2946e
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Porte-cochere on
  columns, colossal pilasters/entablature, fifth chimney, black shutters, quoins, modillions and 1.1m
  sash fix the stage-3 entrance/detail discrepancy with no massing regression; still held because both
  hipped wings are largely blank walls with no wing fenestration in the render, the porte-cochere reads
  as a small table-like canopy, quoins render as dotted blocks, and sash remain tall plain rectangles
  without 12/12 or 8/8 lights.
lon: -73.07930721111111
lat: 43.14035385555556
eave_height_m: 8.8
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000095.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000095.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000095
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Porte-cochere
    on columns, colossal pilasters/entablature, fifth chimney, black shutters, quoins, modillions and
    1.1m sash fix the stage-3 entrance/detail discrepancy with no massing regression; still held because
    both hipped wings are largely blank walls with no wing fenestration in the render, the porte-cochere
    reads as a small table-like canopy, quoins render as dotted blocks, and sash remain tall plain rectangles
    without 12/12 or 8/8 lights.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 4.0
footprint_problem: estate complex; main house only modelled, other 21 structures excluded
sculpt: sculpt.py
anchor:
  lon: -73.07930721111111
  lat: 43.14035385555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001300000096ee096d144552c08067d6adf9914540a08db7f0174552c0cc26c0b0fc914540c97cf612194552c0624e2be0f99145400cff8e4d174552c034d0c65bf8914540fa1dd48f174552c040225cb7f79145402c55585f134552c00cedf71ff4914540cdf0fa27134552c0d0e8b3a8f491454033a83638114552c0a13c3d00f3914540f18a96f2104552c066660badf39145400327367a104552c04e9a0645f3914540b0879bf80f4552c08ff92587f4914540fe0a3e72104552c03b8501f0f49145404ba88537104552c065bcf781f5914540a32fce29124552c052a7f22cf7914540f7ff1609124552c0b73e517ef791454061681ab9134552c0b00518f1f89145400e6d5bef124552c05c8bbbe6fa914540084ec7ad134552c026ba7889fb91454096ee096d144552c08067d6adf9914540
  bbox:
  - -73.0796554
  - 43.1402283
  - -73.0790998
  - 43.140524
publishable: false
---

# 77000095 — Hildene

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 4c2b1cceb1f337ffb192b1696445bffa), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- 1904 Georgian Revival mansion, 14 bays x 2, 2.5-story hipped centre section flanked by 2-story hipped wings, light yellow-brown stucco over marble-faced foundation, wood quoins (Sec.7).
- Projecting central gable-front entrance with colossal pilasters and 1-story flat-roof porte-cochere; 12/12 first-story and 8/8 second-story sash with black shutters; five chimneys; modillion cornice; south dormers.

## Match decision

matched score 44.0, polygon-overlap 1.00, name 'Hildene Main House' (438m from polygon centroid point). Footprint problem: estate complex; main house only modelled, other 21 structures excluded.
Anchor = footprint ring vertex-mean (-73.07930721111111, 43.14035385555556), never the NRHP point.
Eave 8.8m, total 12.4m; Overture height 10.4.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.30/5** (massing_roof 3.5,
openings_bays 3.0, features 2.5, materials_color 3.5,
footprint_fit 4.0). Largest discrepancy: Entrance projection is a full-height 8.8m gabled block, not the projecting gable-front with colossal pilasters plus 1-story flat-roof porte-cochere; only 4 of 5 chimneys, no black shutters/quoins/modillion detail, and all 38 windows are generic 1.5x3.4-3.6m rectangles.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Entrance no longer a bare full-height block: 1-story flat-roof porte-cochere on columns added in front of the projecting gable-front, colossal pilasters + entablature on the entrance face, fifth chimney added, black shutters flanking the front sash, wood quoins at the centre-block corners, modillion blocks under the cornice, and the generic 1.5x3.4-3.6m windows resized to 1.1m sash (0.9-3.7m / 5.0-7.9m).

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 4c2b1cceb1f337ffb192b1696445bffa). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
