---
nrhp_ref: '85000900'
name: Wilson, C. J. (Blinky), House
state: arizona
county: pinal
city: Casa Grande
address: 223 W. 10th
gers_id: 1d6e5939-a86d-4f0e-b2eb-911d2075eb2b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.75580695
lat: 32.88247102
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000900.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000900.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000900
sculpt: sculpt.py
anchor:
  lon: -111.75580695
  lat: 32.88247102
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001d716d4d5ff05bc08231c797f57040405e46562360f05bc0ffaecf9cf5704040a523ca2860f05bc036a0efb8f27040402ff99ffc5df05bc07e665aacf270404088fce9f55df05bc088eefe1df670404088b1964c5ff05bc02febb424f67040401d716d4d5ff05bc08231c797f5704040
  bbox:
  - -111.7558691
  - 32.8824058
  - -111.7557349
  - 32.8825117
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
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

# 85000900 — Wilson, C. J. (Blinky), House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix round (judge scores in JUDGE.md).

## Evidence

Inventory form in Photos PDF (Text not digitized), photo viewed (vegetation): one-and-two-story adobe Spanish Colonial Revival stucco, low-pitched gabled red-tile roofs open eaves, single-story flat addition trimmed red tile, two-story tower northeast corner hipped red-tile roof, balcony on four brackets from second-story front through double French doors, balcony tiled shed roof on corbelled columns with lattice railing, east facade uniform double four-over-four windows first+second floors.

Text PDF digitization and photo viewing are stated in the evidence above;
cache-az4-2 holds the fetched PDFs, extracted text and rendered pages.
Mapillary not used — NPS inventory form/photos were sufficient for form,
or identity is flagged held where they were not decisive.

## Match decision

Score 37.8 dist 2.2m area 135.1m2 L-shaped 12.4x11.6m, margin 13.5; NE lobe read as tower/addition.

Chosen GERS `1d6e5939-a86d-4f0e-b2eb-911d2075eb2b` v2, score 37.8,
dist 2.2 m, area 135.1 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.75580695, 32.88247102), never the NRHP point
(-111.75574206999994, 32.882531191000055).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at -0.8°),
   modelled segment(s) inside the outline where the footprint is merged/complex;
   roof form per evidence, cross-gables kept distinct where documented.
2. Openings/features: doors/windows placed on the modelled wall segments
   named in `sculpt.py` (never bbox), porches attached to their front wall
   with columns/deck/roof legible on the front elevation.
3. Refinement: parapets/bands/pilasters/canopies and only documented
   chimneys/dormers/towers/signage bands; lettering not modelled.

Palette: wall [0.94, 0.88, 0.76, 1] texture `stucco` (documented material,
not generic tan), roof [0.62, 0.26, 0.17, 1], accent [0.2, 0.16, 0.12, 1].
Heights eave 3.6 m / total 6.4 m from stories + photo
proportion. Gaps/inference: unseen elevations follow documented rhythm;
merged/complex/identity uncertainty is flagged in held_reason and match
decision above, not smoothed over.

## Stage 5 fix (az4-2)

Addressed JUDGE.md largest discrepancy: NE tower taller with hipped tile roof and uniform windows both floors, balcony lattice rail 3 sides/brackets/columns, tile shed clean, main gable clipped at tower. Walls/openings panelized
(1.5m) and large slabs/roofs segmented so openings on modelled walls read
without shard intersections; regression vs stage-3: no undocumented
features added, documented openings/features retained. Verified no-arg
`uv run python sculpt.py` writes candidate.gltf = rounds/stage-5.gltf.
Awaiting re-judge.

## Judge reviews

# Independent judge — 85000900 (az4-2 Pinal)

Judge did not sculpt this model. Evidence: nomination inventory form / Section 7 text and photo in cache-az4-2, render of candidate.gltf, README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/2/2/3/3 = 2.40
Verdict: HELD
Largest discrepancy: two-storey NE tower with hipped tile roof and bracketed balcony with lattice railing/tiled shed roof do not read — the model is a blank two-storey block under intersecting tile slabs
footprintProblem: none

## Critique
Red-tile/stucco palette and a flat tile-trimmed addition are present, and east double four-over-four windows appear on one elevation. But the balcony/French doors, corbelled columns and tower identity are missing in the render, walls are largely blank, and roof planes overlap with holes. Footprint score 37.8, 135.1m2 L-shape with NE lobe read as tower/addition — plan plausible, elevation not.

## Regression / detail check
Stage 3 = candidate. Roof complexity added without the documented balcony/tower features; windows are sparse and irregularly placed in view.

## Re-judge — stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination Section 7 / inventory form and Photos PDF from cache (cache-az4-0 for 02000xxx, cache-az4-2 for 8500xxxx), candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered with pipeline/render_gltf_png.py plus multi-angle check, compared with rounds/stage-3.gltf. Renderer is tan/texture-blind; materials scored from sculpt.py palette/README. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: two-storey NE tower/balcony read only from some angles; east windows are bowtie shards
footprintProblem: none

### Critique
One-and-two-storey adobe Spanish Colonial Revival stucco house with low red-tile gables/open eaves, flat tile-trimmed addition, taller NE tower with hipped tile roof and uniform windows, balcony with lattice railing on three sides, brackets/corbelled columns and tiled shed roof, French doors and east double four-over-four windows. Tile/stucco palette strong.

### Regression / detail check
Regression vs stage-3: tower/balcony/lattice are documented fixes, main gable clipped at tower, no evidenced feature deleted; panel grid/bowtie windows remain. Detail check: balcony/tower silhouette legible in multi-angle, no invented signage.
