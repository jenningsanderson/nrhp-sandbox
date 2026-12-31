---
nrhp_ref: '85000919'
name: Pioneer Market
state: arizona
county: pinal
city: Casa Grande
address: 119 Florence St.
gers_id: 8216bdf9-8bc4-47ad-b192-7420e8c59125
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.7547123
lat: 32.87643717
eave_height_m: 4.8
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000919.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000919.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000919
sculpt: sculpt.py
anchor:
  lon: -111.7547123
  lat: 32.87643717
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000008c6dad8a4bf05bc0f243a511337040407fbc57ad4cf05bc03fada23f347040407261eea44ff05bc0843012352c704040b4cc7dcd4df05bc06765564a2a704040affbd86e4cf05bc01e4bc4002e70404079419f234df05bc0eeac82bd2e7040408c6dad8a4bf05bc0f243a51133704040
  bbox:
  - -111.7548611
  - 32.8762906
  - -111.7546107
  - 32.8765945
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000919 — Pioneer Market

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix round (judge scores in JUDGE.md).

## Evidence

Inventory form in Photos PDF (Text not digitized), photo viewed: one-story masonry rectangular Pioneer Market, two-bay brick facade articulated by three pilasters, three-course parapet cap, string course/frieze between bays, original commercial fronts below later canopy, each bay central single glass-panel wood door flanked by three-quarter-height multilight windows, plywood-infilled clerestory above canopy used for signage, south facade four windows + door with transom and three-course segmental arch.

Text PDF digitization and photo viewing are stated in the evidence above;
cache-az4-2 holds the fetched PDFs, extracted text and rendered pages.
Mapillary not used — NPS inventory form/photos were sufficient for form,
or identity is flagged held where they were not decisive.

## Match decision

Point-in-footprint score 90.0 area 313.1m2 L-shaped 32.0x12.3m, margin 61.6; long axis read as depth, two-bay facade at NE short end (photo side wall + storefront), SW lobe rear addition.

Chosen GERS `8216bdf9-8bc4-47ad-b192-7420e8c59125` v1, score 90.0,
dist 0.0 m, area 313.1 m², sources OpenStreetMap, USGS Lidar.
Anchor = footprint ring vertex-mean (-111.7547123, 32.87643717), never the NRHP point
(-111.75472869699996, 32.876493606000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 58.0°),
   modelled segment(s) inside the outline where the footprint is merged/complex;
   roof form per evidence, cross-gables kept distinct where documented.
2. Openings/features: doors/windows placed on the modelled wall segments
   named in `sculpt.py` (never bbox), porches attached to their front wall
   with columns/deck/roof legible on the front elevation.
3. Refinement: parapets/bands/pilasters/canopies and only documented
   chimneys/dormers/towers/signage bands; lettering not modelled.

Palette: wall [0.64, 0.34, 0.26, 1] texture `brick` (documented material,
not generic tan), roof [0.45, 0.43, 0.41, 1], accent [0.18, 0.2, 0.22, 1].
Heights eave 4.8 m / total 5.4 m from stories + photo
proportion. Gaps/inference: unseen elevations follow documented rhythm;
merged/complex/identity uncertainty is flagged in held_reason and match
decision above, not smoothed over.

## Stage 5 fix (az4-2)

Addressed JUDGE.md largest discrepancy: modelled depth shrunk 32m merged to 18m documented rectangle, brick facade pilasters/cap/string/canopy panelled, paired storefronts + clerestory legible. Walls/openings panelized
(1.5m) and large slabs/roofs segmented so openings on modelled walls read
without shard intersections; regression vs stage-3: no undocumented
features added, documented openings/features retained. Verified no-arg
`uv run python sculpt.py` writes candidate.gltf = rounds/stage-5.gltf.
Awaiting re-judge.

## Judge reviews

# Independent judge — 85000919 (az4-2 Pinal)

Judge did not sculpt this model. Evidence: nomination inventory form / Section 7 text and photo in cache-az4-2, render of candidate.gltf, README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/2/2/2/3 = 2.20
Verdict: HELD
Largest discrepancy: two-bay brick facade with three pilasters, parapet cap, string course and paired storefronts is not legible — the model reads as a long blank shed with one small side window
footprintProblem: complex

## Critique
Long rectangular masonry mass and canopy strip are present, but brick is flat beige, the NE short-end facade orientation is inferred, plywood clerestory/signage band and each bay's central door flanked by multilight windows do not read, and the south facade's four windows + transom door are missing in view. Point-in footprint score 90, 313.1m2 L-shape including SW rear lobe.

## Regression / detail check
Stage 3 = candidate. Openings/features stages did not establish the regular two-bay rhythm; no signage lettering invented, which is correct, but the clerestory band itself is absent.

## Re-judge — stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination Section 7 / inventory form and Photos PDF from cache (cache-az4-0 for 02000xxx, cache-az4-2 for 8500xxxx), candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered with pipeline/render_gltf_png.py plus multi-angle check, compared with rounds/stage-3.gltf. Renderer is tan/texture-blind; materials scored from sculpt.py palette/README. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3/3.5/3/3 = 3.20
Verdict: HELD
Largest discrepancy: facade-end orientation is inferred and south facade openings are sparse; storefront glass is bowtie-sharded
footprintProblem: complex

### Critique
Modelled depth shrunk from 32 m merged mass to 18 m documented rectangle; two-bay brick facade with three pilasters, three-course parapet cap, string course/frieze, canopy, paired storefronts (central door flanked by multilight windows) and plywood clerestory band now legible from facade angle. Brick palette in sculpt.py is correct despite tan render. South four windows/transom door are only partly shown.

### Regression / detail check
Regression vs stage-3: facade rhythm/clerestory restored, no signage lettering invented, no evidenced feature deleted; panel grid remains. Detail check: pilasters/cap/string course legible, clerestory band present without text.
