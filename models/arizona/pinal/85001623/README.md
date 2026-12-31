---
nrhp_ref: '85001623'
name: Period Revival House
state: arizona
county: pinal
city: Casa Grande
address: 905 N. Lehmberg
gers_id: 965a3b22-c8d6-4751-aecc-82c7a7f9ef2a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.74354028
lat: 32.8825675
eave_height_m: 3.5
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001623.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001623.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001623
sculpt: sculpt.py
anchor:
  lon: -111.74354028
  lat: 32.8825675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000072cdd36f95ef5bc03e586bcdfb7040403cf9f4d896ef5bc050954ad3fb704040cbb3dce396ef5bc0f4aa2924f4704040cbe7267b95ef5bc0e26d4a1ef470404072cdd36f95ef5bc03e586bcdfb704040
  bbox:
  - -111.7435846
  - 32.8824499
  - -111.7434959
  - 32.8826851
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001623 — Period Revival House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix round (judge scores in JUDGE.md).

## Evidence

Text addendum + inventory form in Photos PDF, photo viewed: L-shaped single-story stucco Tudor Revival, steep primary gable ridge parallel front facade intersected by steep projecting frontispiece gable clapboarded on gable end, small gable dormer north side, wood-shingle roof, flat carport north face, clapboard gable ends tall narrow vents, open-eave lattice porch protecting central entry, awning over large three-light casement south facade + small window by front door, two stucco chimneys east and front slope by dormer.

Text PDF digitization and photo viewing are stated in the evidence above;
cache-az4-2 holds the fetched PDFs, extracted text and rendered pages.
Mapillary not used — NPS inventory form/photos were sufficient for form,
or identity is flagged held where they were not decisive.

## Match decision

Nearest score 32.2 dist 7.8m area 208.5m2 25.9x8.0m N-S rectangle, margin 4.9 over 448m2 L south; score<34 identity_held. Length read as house south segment + north carport inside footprint.

Chosen GERS `965a3b22-c8d6-4751-aecc-82c7a7f9ef2a` v2, score 32.2,
dist 7.8 m, area 208.5 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.74354028, 32.8825675), never the NRHP point
(-111.74366103199998, 32.88242338200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 89.4°),
   modelled segment(s) inside the outline where the footprint is merged/complex;
   roof form per evidence, cross-gables kept distinct where documented.
2. Openings/features: doors/windows placed on the modelled wall segments
   named in `sculpt.py` (never bbox), porches attached to their front wall
   with columns/deck/roof legible on the front elevation.
3. Refinement: parapets/bands/pilasters/canopies and only documented
   chimneys/dormers/towers/signage bands; lettering not modelled.

Palette: wall [0.94, 0.89, 0.79, 1] texture `stucco` (documented material,
not generic tan), roof [0.4, 0.31, 0.21, 1], accent [0.22, 0.18, 0.12, 1].
Heights eave 3.5 m / total 6.4 m from stories + photo
proportion. Gaps/inference: unseen elevations follow documented rhythm;
merged/complex/identity uncertainty is flagged in held_reason and match
decision above, not smoothed over.

## Stage 5 fix (az4-2)

Addressed JUDGE.md largest discrepancy: carport shrunk to 6m panelled, frontispiece gable panelled/valley-clipped, lattice porch rail 3 sides, central entry legible. Walls/openings panelized
(1.5m) and large slabs/roofs segmented so openings on modelled walls read
without shard intersections; regression vs stage-3: no undocumented
features added, documented openings/features retained. Verified no-arg
`uv run python sculpt.py` writes candidate.gltf = rounds/stage-5.gltf.
Awaiting re-judge.

## Judge reviews

# Independent judge — 85001623 (az4-2 Pinal)

Judge did not sculpt this model. Evidence: nomination inventory form / Section 7 text and photo in cache-az4-2, render of candidate.gltf, README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/2/3/3/2 = 2.40
Verdict: HELD
Largest discrepancy: projecting frontispiece gable, lattice porch and central entry do not read; a huge flat carport slab dominates the north end
footprintProblem: complex

## Critique
Steep primary gable, two stucco chimneys, small dormer mass and awning over a south casement are present in outline, with shingle/stucco colours plausible. Clapboard gable ends/vents, three-light casement and porch are not legible and walls are blank. Nearest footprint score 32.2, 208.5m2 25.9x8.0m, identity_held, length read as house+carport — the carport slab makes the whole read too big.

## Regression / detail check
Stage 3 = candidate. Chimneys/dormer are evidence-based; carport complexity and blank walls regress identity, openings lost regularity.

## Re-judge — stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination Section 7 / inventory form and Photos PDF from cache (cache-az4-0 for 02000xxx, cache-az4-2 for 8500xxxx), candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered with pipeline/render_gltf_png.py plus multi-angle check, compared with rounds/stage-3.gltf. Renderer is tan/texture-blind; materials scored from sculpt.py palette/README. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/2.5/3.5/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: flat carport slab still dominates the north end and footprint length includes carport (identity_held, score<34)
footprintProblem: complex

### Critique
L-shaped stucco Tudor Revival house with steep primary gable parallel to front, projecting frontispiece gable, small north dormer, wood-shingle roof, clapboard gable ends/vents, lattice porch protecting central entry, awning over three-light south casement, small window by door and two stucco chimneys. Carport shrunk/panelled to 6 m but still reads as a large detached slab; windows are bowtie shards.

### Regression / detail check
Regression vs stage-3: frontispiece/porch/entry legibility improved and carport shrunk, chimneys/dormer retained; panel grid and carport complexity remain. Detail check: chimneys/dormer/frontispiece legible, no invented signage.
