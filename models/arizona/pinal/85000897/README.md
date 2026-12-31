---
nrhp_ref: '85000897'
name: Vasquez House
state: arizona
county: pinal
city: Casa Grande
address: 114 E. Florence Blvd.
gers_id: c4ef43db-5ed4-41e9-ba8b-39c10cb0b0c8
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.75298213
lat: 32.87988584
eave_height_m: 3.8
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000897.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000897.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000897
sculpt: sculpt.py
anchor:
  lon: -111.75298213
  lat: 32.87988584
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000046860b2ff05bc02faaa0fda37040408d367d2c33f05bc0dcab45faa37040402d173b2b33f05bc00e76d4e29d7040405e73fd7131f05bc038f581e49d70404028d3687231f05bc04441dfcc9e704040a62897c62ff05bc06dc08cce9e704040708802c72ff05bc00eccc0b79f704040a026440a2ff05bc0a28b97b89f7040400046860b2ff05bc02faaa0fda3704040
  bbox:
  - -111.7531234
  - 32.8798183
  - -111.7528711
  - 32.8800046
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000897 — Vasquez House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix round (judge scores in JUDGE.md).

## Evidence

Inventory form in Photos PDF (Text not digitized), photo viewed: single-story random-field-stone house basically U-shaped, irregular front (south) facade, principal+east wings flat roof/parapet Pueblo influence, clay-tile wing roof intersecting below parapet, flat stucco rear-east addition, lower shed rear addition horizontal siding, main entry under slight shed roof on west side of protruding east wing, west gable-end front central segmental flat-arched 12-light window, opposite facade bell-arched 21-light window + eight-pane sidelights, central recessed segmental-arch 16-light window + sidelights, attic vents above east/west front windows, tapered field-stone wall from entry.

Text PDF digitization and photo viewing are stated in the evidence above;
cache-az4-2 holds the fetched PDFs, extracted text and rendered pages.
Mapillary not used — NPS inventory form/photos were sufficient for form,
or identity is flagged held where they were not decisive.

## Match decision

Rejected nearest cda3a9aa (score 38.0, L-shape missing SW quadrant, front width only 7.6m) for c4ef43db (score 36.5 dist 3.5m area 429.1m2) whose stepped south facade matches U-shaped irregular front with west/center/east masses; margin negative so identity_held. Footprint includes rear additions.

Chosen GERS `c4ef43db-5ed4-41e9-ba8b-39c10cb0b0c8` v1, score 36.5,
dist 3.5 m, area 429.1 m², sources OpenStreetMap, USGS Lidar.
Anchor = footprint ring vertex-mean (-111.75298213, 32.87988584), never the NRHP point
(-111.75283367099996, 32.87993284200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 0.1°),
   modelled segment(s) inside the outline where the footprint is merged/complex;
   roof form per evidence, cross-gables kept distinct where documented.
2. Openings/features: doors/windows placed on the modelled wall segments
   named in `sculpt.py` (never bbox), porches attached to their front wall
   with columns/deck/roof legible on the front elevation.
3. Refinement: parapets/bands/pilasters/canopies and only documented
   chimneys/dormers/towers/signage bands; lettering not modelled.

Palette: wall [0.68, 0.6, 0.5, 1] texture `stone` (documented material,
not generic tan), roof [0.6, 0.3, 0.2, 1], accent [0.2, 0.16, 0.12, 1].
Heights eave 3.8 m / total 4.6 m from stories + photo
proportion. Gaps/inference: unseen elevations follow documented rhythm;
merged/complex/identity uncertainty is flagged in held_reason and match
decision above, not smoothed over.

## Stage 5 fix (az4-2)

Addressed JUDGE.md largest discrepancy: rear additions shrunk/low flat panelled (no striped tile mass), clay-tile wing clipped below flat parapets, sidelights/vents/tapered entry wall, darker field-stone. Walls/openings panelized
(1.5m) and large slabs/roofs segmented so openings on modelled walls read
without shard intersections; regression vs stage-3: no undocumented
features added, documented openings/features retained. Verified no-arg
`uv run python sculpt.py` writes candidate.gltf = rounds/stage-5.gltf.
Awaiting re-judge.

## Judge reviews

# Independent judge — 85000897 (az4-2 Pinal)

Judge did not sculpt this model. Evidence: nomination inventory form / Section 7 text and photo in cache-az4-2, render of candidate.gltf, README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/2/2/2/3 = 2.40
Verdict: HELD
Largest discrepancy: U-shaped stone house's flat parapet wings and clay-tile wing are overwhelmed by a huge striped tile roof over the rear additions; field-stone is flat beige
footprintProblem: complex

## Critique
Stepped/U front masses and a flat-roof parapet block are present, but the segmental/bell-arched multi-light windows with sidelights render as triangular shards, attic vents and tapered stone entry wall are missing, and the main entry under its shed roof does not read. Reassigned footprint (score 36.5, 429.1m2, identity_held, includes rear additions) matches the irregular front in plan but not in elevation.

## Regression / detail check
Stage 3 = candidate. Tile-strip complexity was added without evidence at that scale; regular arched windows became irregular shards — a clear regression.

## Re-judge — stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination Section 7 / inventory form and Photos PDF from cache (cache-az4-0 for 02000xxx, cache-az4-2 for 8500xxxx), candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered with pipeline/render_gltf_png.py plus multi-angle check, compared with rounds/stage-3.gltf. Renderer is tan/texture-blind; materials scored from sculpt.py palette/README. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/2.5/3/3/3 = 2.90
Verdict: HELD
Largest discrepancy: segmental/bell-arched multi-light windows with sidelights render as bowtie shards; U-shaped front remains weak
footprintProblem: complex

### Critique
Random field-stone U-shaped house with flat parapet principal/east wings, clay-tile wing clipped below parapets, shrunk low flat rear additions (striped tile mass removed), entry shed/tapered stone wall, attic vents and darker field-stone palette. Large arched windows are present in position but not legible as 12/16/21-light units; black rear shed band and striped tile roof remain.

### Regression / detail check
Regression vs stage-3: rear-addition shrinkage and sidelights/vents/tapered wall are documented, no evidenced feature deleted; arched-window regularity regressed into shards. Detail check: parapet/tile-wing silhouette improved, no invented chimney/signage.
