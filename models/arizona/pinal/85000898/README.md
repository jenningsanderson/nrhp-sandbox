---
nrhp_ref: '85000898'
name: Ward's Variety Store
state: arizona
county: pinal
city: Casa Grande
address: 112 N. Sacaton
gers_id: 7dfd2824-6295-4ff8-bec1-4b15c5d49e62
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.75607555
lat: 32.87691797
eave_height_m: 4.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000898.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000898.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000898
sculpt: sculpt.py
anchor:
  lon: -111.75607555
  lat: 32.87691797
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003f2773e261f05bc0f23279b93e704040fdd2eccb63f05bc0032269dc40704040f66e3d5464f05bc0a44d7a843f70404056325b0d64f05bc0fdf49f353f7040404a84a16964f05bc0f2a8424d3e70404062b59ec662f05bc088122d793c7040403f2773e261f05bc0f23279b93e704040
  bbox:
  - -111.7561287
  - 32.8768455
  - -111.7559744
  - 32.8769794
publishable: false
footprint_problem: none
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

# 85000898 — Ward's Variety Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix round (judge scores in JUDGE.md).

## Evidence

Inventory form in Photos PDF (Text not digitized), photo viewed: single-story stuccoed-adobe commercial, false front curvilinear parapet with cap, rectangular plan, later corrugated-metal porch roof across front on three slender columns, large fixed-glass window with wood panels below on narrow main facade plus single-leaf door with transom, identical structure once adjacent south.

Text PDF digitization and photo viewing are stated in the evidence above;
cache-az4-2 holds the fetched PDFs, extracted text and rendered pages.
Mapillary not used — NPS inventory form/photos were sufficient for form,
or identity is flagged held where they were not decisive.

## Match decision

Score 35.9 dist 4.1m area 112.6m2 L-shaped 13.1x9.1m, margin 9.3 over 844.9m2 block rejected on size; narrow facade segment modelled with porch inside footprint front strip.

Chosen GERS `7dfd2824-6295-4ff8-bec1-4b15c5d49e62` v1, score 35.9,
dist 4.1 m, area 112.6 m², sources OpenStreetMap, USGS Lidar.
Anchor = footprint ring vertex-mean (-111.75607555, 32.87691797), never the NRHP point
(-111.75601560599995, 32.876981939000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at -33.4°),
   modelled segment(s) inside the outline where the footprint is merged/complex;
   roof form per evidence, cross-gables kept distinct where documented.
2. Openings/features: doors/windows placed on the modelled wall segments
   named in `sculpt.py` (never bbox), porches attached to their front wall
   with columns/deck/roof legible on the front elevation.
3. Refinement: parapets/bands/pilasters/canopies and only documented
   chimneys/dormers/towers/signage bands; lettering not modelled.

Palette: wall [0.94, 0.88, 0.76, 1] texture `stucco` (documented material,
not generic tan), roof [0.6, 0.62, 0.64, 1], accent [0.18, 0.2, 0.22, 1].
Heights eave 4.4 m / total 5.8 m from stories + photo
proportion. Gaps/inference: unseen elevations follow documented rhythm;
merged/complex/identity uncertainty is flagged in held_reason and match
decision above, not smoothed over.

## Stage 5 fix (az4-2)

Addressed JUDGE.md largest discrepancy: curvilinear false-front parapet in 20 cosine segments with following cap, low roof set back, porch shed clean. Walls/openings panelized
(1.5m) and large slabs/roofs segmented so openings on modelled walls read
without shard intersections; regression vs stage-3: no undocumented
features added, documented openings/features retained. Verified no-arg
`uv run python sculpt.py` writes candidate.gltf = rounds/stage-5.gltf.
Awaiting re-judge.

## Judge reviews

# Independent judge — 85000898 (az4-2 Pinal)

Judge did not sculpt this model. Evidence: nomination inventory form / Section 7 text and photo in cache-az4-2, render of candidate.gltf, README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/3/3/3/3 = 2.80
Verdict: HELD
Largest discrepancy: false-front curvilinear parapet with cap is rendered as stepped rectangular panels beneath an oversized hip-like roof
footprintProblem: none

## Critique
Later corrugated porch roof on slender columns, large fixed-glass window with panels below and single-leaf door area are present on the narrow facade; stucco/metal colours plausible. The curvilinear parapet — the building's identity silhouette — and door transom do not read. Footprint score 35.9, 112.6m2 L-shape, narrow facade segment with porch in the front strip; size is plausible.

## Regression / detail check
Stage 3 = candidate. Porch/storefront help, but parapet curve was simplified and roof mass grew beyond the false-front reading; no signage invented.

## Re-judge — stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination Section 7 / inventory form and Photos PDF from cache (cache-az4-0 for 02000xxx, cache-az4-2 for 8500xxxx), candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered with pipeline/render_gltf_png.py plus multi-angle check, compared with rounds/stage-3.gltf. Renderer is tan/texture-blind; materials scored from sculpt.py palette/README. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3/3.5/3/3 = 3.20
Verdict: HELD
Largest discrepancy: curvilinear false-front parapet is shallow/scalloped and gabled roof behind it still dominates
footprintProblem: none

### Critique
Single-storey stuccoed-adobe commercial false front with curvilinear parapet in cosine segments and following cap, low roof set back, later corrugated porch roof on three slender columns, large fixed-glass window with wood panels below and single-leaf door. Stucco/metal palette plausible. Door transom and storefront glass (white triangle shard) are weak.

### Regression / detail check
Regression vs stage-3: parapet curve restored and porch slope cleaned, no evidenced feature deleted or signage invented; panel grid/bowtie glass remain. Detail check: false-front silhouette now legible.
