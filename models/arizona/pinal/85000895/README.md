---
nrhp_ref: '85000895'
name: Stone Bungalow
state: arizona
county: pinal
city: Casa Grande
address: 515 E. 3rd St.
gers_id: 7bd2a906-8983-41b2-a9d3-eff2e7a9094b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.74926872
lat: 32.87557142
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000895.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000895.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000895
sculpt: sculpt.py
anchor:
  lon: -111.74926872
  lat: 32.87557142
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000c68b8521f2ef5bc008ad872f13704040481f4ebbf3ef5bc0781a7ad5147040405f306e59f4ef5bc0e432c92313704040418af0e5f4ef5bc079aae8b4137040409a739593f5ef5bc03e986fd8117040406c26df6cf3ef5bc0ce7234a20f704040c68b8521f2ef5bc008ad872f13704040
  bbox:
  - -111.7493638
  - 32.8754771
  - -111.7491535
  - 32.8756358
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000895 — Stone Bungalow

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix round (judge scores in JUDGE.md).

## Evidence

Inventory form in Photos PDF (Text not digitized), photo viewed: small one-story stone Craftsman bungalow, medium-pitched gable with two low shed dormers toward front, porch full length with low stone walls capped concrete, stone stoop/sidewalk walls, porch shed roof open eaves on truncated boxed wood columns on porch walls, stone chimney west facade beside shed carport, front triplet three-over-one wood casements flanking central entry, smaller three-over-one casements elsewhere.

Text PDF digitization and photo viewing are stated in the evidence above;
cache-az4-2 holds the fetched PDFs, extracted text and rendered pages.
Mapillary not used — NPS inventory form/photos were sufficient for form,
or identity is flagged held where they were not decisive.

## Match decision

Nearest by size convergence: score 25.9 dist 14.1m area 177.6m2 L-shaped 14.5x14.1m vs near-equal-distance 44.9m2 candidate rejected as too small for bungalow+porch; score<34 so identity_held assumptive. Point offset NW of footprint.

Chosen GERS `7bd2a906-8983-41b2-a9d3-eff2e7a9094b` v2, score 25.9,
dist 14.1 m, area 177.6 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.74926872, 32.87557142), never the NRHP point
(-111.74948343299997, 32.87562318200003).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at -31.3°),
   modelled segment(s) inside the outline where the footprint is merged/complex;
   roof form per evidence, cross-gables kept distinct where documented.
2. Openings/features: doors/windows placed on the modelled wall segments
   named in `sculpt.py` (never bbox), porches attached to their front wall
   with columns/deck/roof legible on the front elevation.
3. Refinement: parapets/bands/pilasters/canopies and only documented
   chimneys/dormers/towers/signage bands; lettering not modelled.

Palette: wall [0.68, 0.6, 0.5, 1] texture `stone` (documented material,
not generic tan), roof [0.38, 0.3, 0.22, 1], accent [0.22, 0.18, 0.12, 1].
Heights eave 3.4 m / total 5.6 m from stories + photo
proportion. Gaps/inference: unseen elevations follow documented rhythm;
merged/complex/identity uncertainty is flagged in held_reason and match
decision above, not smoothed over.

## Stage 5 fix (az4-2)

Addressed JUDGE.md largest discrepancy: two low shed dormers toward front, porch shed single clean slope, triplet casements as three regular lights, darker stone. Walls/openings panelized
(1.5m) and large slabs/roofs segmented so openings on modelled walls read
without shard intersections; regression vs stage-3: no undocumented
features added, documented openings/features retained. Verified no-arg
`uv run python sculpt.py` writes candidate.gltf = rounds/stage-5.gltf.
Awaiting re-judge.

## Judge reviews

# Independent judge — 85000895 (az4-2 Pinal)

Judge did not sculpt this model. Evidence: nomination inventory form / Section 7 text and photo in cache-az4-2, render of candidate.gltf, README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: only one low shed dormer reads (two documented toward the front) and the porch shed roof breaks into triangular shards over the triplet casements
footprintProblem: none

## Critique
Stone bungalow mass, full-length porch on truncated boxed columns over low walls, stone stoop and west chimney are present. Front triplet three-over-one casements flanking the entry are hidden/sharded, stone is flat beige with no masonry reading, and the west shed carport is not legible. Match is size-convergence, score 25.9, identity_held, though 177.6m2 is plausible for bungalow+porch.

## Regression / detail check
Stage 3 = candidate. Porch columns/chimney help; dormer count and porch-roof shards are detail regressions, windows lose their regular triplet rhythm.

## Re-judge — stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination Section 7 / inventory form and Photos PDF from cache (cache-az4-0 for 02000xxx, cache-az4-2 for 8500xxxx), candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered with pipeline/render_gltf_png.py plus multi-angle check, compared with rounds/stage-3.gltf. Renderer is tan/texture-blind; materials scored from sculpt.py palette/README. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: identity_held size-convergence match (score 25.9) and triplet casements still partly shard-like
footprintProblem: none

### Critique
Stone Craftsman bungalow with medium gable, two low shed dormers toward front, clean single-slope porch shed roof on truncated boxed columns over low stone walls, stone stoop, west stone chimney beside shed carport, triplet three-over-one casements flanking central entry. Darker stone palette/texture from sculpt.py is correct. Mean is held below pass by identity/opening cleanliness, not form.

### Regression / detail check
Regression vs stage-3: second dormer and clean porch slope are documented, triplet rhythm restored; panel grid remains. Detail check: dormers/chimney legible, no invented signage.
