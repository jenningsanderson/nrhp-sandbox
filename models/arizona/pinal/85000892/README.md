---
nrhp_ref: '85000892'
name: Saint Anthony's Church and Rectory
state: arizona
county: pinal
city: Casa Grande
address: 215 N. Picacho
gers_id: 269bae84-e4c0-4313-80b6-49b477b81993
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.75260433
lat: 32.87571407
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000892.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000892.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000892
sculpt: sculpt.py
anchor:
  lon: -111.75260433
  lat: 32.87571407
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b5a3dd8d2af05bc016b8e11c1a70404001f6d1a92bf05bc05d4a02791b7040400751ad742df05bc06519e258177040407416ac2729f05bc0f1fa27131270404039ea8dff27f05bc007a74fbc147040407fd29a302bf05bc03533e9a518704040b5a3dd8d2af05bc016b8e11c1a704040
  bbox:
  - -111.7527744
  - 32.8755516
  - -111.7524413
  - 32.8758384
publishable: false
footprint_problem: complex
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000892 — Saint Anthony's Church and Rectory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix round (judge scores in JUDGE.md).

## Evidence

Inventory form in Photos PDF (Text not digitized), photo viewed: small Spanish Colonial Revival stucco-over-adobe church, gabled roof, bell tower with small cross at north corner of front facade rising slightly above roof, rear gabled addition + smaller addition, central arched wood door in tiled recess, small circular stained-glass window in gable above, tower four arched openings in diamond pattern with curvilinear termination, ground niche statue, north facade five arched openings, stuccoed adobe rectory south conforming in detail.

Text PDF digitization and photo viewing are stated in the evidence above;
cache-az4-2 holds the fetched PDFs, extracted text and rendered pages.
Mapillary not used — NPS inventory form/photos were sufficient for form,
or identity is flagged held where they were not decisive.

## Match decision

Point-in-footprint score 90.0, area 385.6m2 L-shaped 30.4x17.3m, margin 66.3; footprint contains church+rectory+rear additions, modelled as distinct masses inside outline.

Chosen GERS `269bae84-e4c0-4313-80b6-49b477b81993` v2, score 90.0,
dist 0.0 m, area 385.6 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.75260433, 32.87571407), never the NRHP point
(-111.75258400799999, 32.87569472100006).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at -35.9°),
   modelled segment(s) inside the outline where the footprint is merged/complex;
   roof form per evidence, cross-gables kept distinct where documented.
2. Openings/features: doors/windows placed on the modelled wall segments
   named in `sculpt.py` (never bbox), porches attached to their front wall
   with columns/deck/roof legible on the front elevation.
3. Refinement: parapets/bands/pilasters/canopies and only documented
   chimneys/dormers/towers/signage bands; lettering not modelled.

Palette: wall [0.95, 0.9, 0.8, 1] texture `stucco` (documented material,
not generic tan), roof [0.55, 0.3, 0.2, 1], accent [0.22, 0.18, 0.14, 1].
Heights eave 4.6 m / total 7.4 m from stories + photo
proportion. Gaps/inference: unseen elevations follow documented rhythm;
merged/complex/identity uncertainty is flagged in held_reason and match
decision above, not smoothed over.

## Stage 5 fix (az4-2)

Addressed JUDGE.md largest discrepancy: tower enlarged/taller with 4 arched diamond openings, curvilinear cap segments, legible cross, tiled recess jambs clear of door, 5 north arches on nave wall. Walls/openings panelized
(1.5m) and large slabs/roofs segmented so openings on modelled walls read
without shard intersections; regression vs stage-3: no undocumented
features added, documented openings/features retained. Verified no-arg
`uv run python sculpt.py` writes candidate.gltf = rounds/stage-5.gltf.
Awaiting re-judge.

## Judge reviews

# Independent judge — 85000892 (az4-2 Pinal)

Judge did not sculpt this model. Evidence: nomination inventory form / Section 7 text and photo in cache-az4-2, render of candidate.gltf, README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: bell tower is too small/low and its four arched diamond-pattern openings, curvilinear termination and cross are not legible; front door recess renders as a red triangular shard
footprintProblem: complex

## Critique
Gabled stucco church, circular stained-glass window in the gable, arched tower opening and rectory/rear masses behind are recognisable, with a plausible tile/stucco palette. The five arched north-facade openings, ground niche statue and tiled door recess do not read in the render. One L-shaped 385.6m2 footprint contains church+rectory+additions, modelled as distinct masses.

## Regression / detail check
Stage 3 = candidate. Round window/tower help identity; door-recess shard and missing statue/cross detail are silhouette-detail failures, not over-complication elsewhere.

## Re-judge — stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination Section 7 / inventory form and Photos PDF from cache (cache-az4-0 for 02000xxx, cache-az4-2 for 8500xxxx), candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered with pipeline/render_gltf_png.py plus multi-angle check, compared with rounds/stage-3.gltf. Renderer is tan/texture-blind; materials scored from sculpt.py palette/README. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3/3 = 3.30
Verdict: HELD
Largest discrepancy: church+rectory+additions share one complex footprint; ground niche statue and tiled recess remain weak
footprintProblem: complex

### Critique
Spanish Colonial stucco church with gabled roof, enlarged bell tower with four arched diamond openings, curvilinear cap segments and legible cross, central arched door in tiled recess, circular stained-glass gable window, five arched north openings, rear additions and rectory mass. Palette plausible. Red recess jambs overstate tile and statue niche does not read.

### Regression / detail check
Regression vs stage-3: tower/cross/arches are documented fixes, red triangular door shard removed; panel grid/bowtie openings remain. Detail check: cross (not spire) and round window legible.
