---
nrhp_ref: '85000899'
name: White House
state: arizona
county: pinal
city: Casa Grande
address: 901 N. Morrison
gers_id: e9dcc96b-a51d-4ce9-b0aa-409701009d82
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.7469244
lat: 32.88188702
eave_height_m: 3.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000899.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000899.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000899
sculpt: sculpt.py
anchor:
  lon: -111.7469244
  lat: 32.88188702
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000af12e280ccef5bc0dfa5d425e370404061f998b4ceef5bc0f1e2b32be37040401f381db7ceef5bc09f1edb32e07040406e516683ccef5bc022a1d22de0704040af12e280ccef5bc0dfa5d425e3704040
  bbox:
  - -111.7469919
  - 32.8818414
  - -111.7468569
  - 32.8819327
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

# 85000899 — White House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix round (judge scores in JUDGE.md).

## Evidence

Inventory form in Photos PDF (Text not digitized) + Period Revival addendum naming White House Tudor half-timber/stucco main gables, photo looking northwest viewed: one-story irregular Tudor Revival, steep double-pitched roof bellcasting over front porch, offset gable south face with chimney between wing and main, adjacent wing gable end shiplap, three north/south gables half-timbered stucco with vertical board framing, porch roof on three pairs flared wood posts on concrete porch, two rear hip-roof wings making U with large three eight-light windows, south wing side entry double step, triangular dormer between additions filled with AC.

Text PDF digitization and photo viewing are stated in the evidence above;
cache-az4-2 holds the fetched PDFs, extracted text and rendered pages.
Mapillary not used — NPS inventory form/photos were sufficient for form,
or identity is flagged held where they were not decisive.

## Match decision

Nearest score 32.0 dist 8.0m area 126.0m2 12.6x10.0m height 10.2 in Overture (steep roof signal), margin 8.3; score<34 identity_held assumptive. Rear U wings modelled inside rectangle east strip; footprint may be main block only.

Chosen GERS `e9dcc96b-a51d-4ce9-b0aa-409701009d82` v1, score 32.0,
dist 8.0 m, area 125.9 m², sources OpenStreetMap, USGS Lidar.
Anchor = footprint ring vertex-mean (-111.7469244, 32.88188702), never the NRHP point
(-111.74707723599994, 32.88186174600003).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at -0.4°),
   modelled segment(s) inside the outline where the footprint is merged/complex;
   roof form per evidence, cross-gables kept distinct where documented.
2. Openings/features: doors/windows placed on the modelled wall segments
   named in `sculpt.py` (never bbox), porches attached to their front wall
   with columns/deck/roof legible on the front elevation.
3. Refinement: parapets/bands/pilasters/canopies and only documented
   chimneys/dormers/towers/signage bands; lettering not modelled.

Palette: wall [0.95, 0.92, 0.84, 1] texture `stucco` (documented material,
not generic tan), roof [0.36, 0.28, 0.2, 1], accent [0.24, 0.18, 0.12, 1].
Heights eave 3.6 m / total 6.8 m from stories + photo
proportion. Gaps/inference: unseen elevations follow documented rhythm;
merged/complex/identity uncertainty is flagged in held_reason and match
decision above, not smoothed over.

## Stage 5 fix (az4-2)

Addressed JUDGE.md largest discrepancy: gable intersections valley-clipped/panelled, half-timber verticals following all gable triangles + shiplap horizontals, porch slope clean. Walls/openings panelized
(1.5m) and large slabs/roofs segmented so openings on modelled walls read
without shard intersections; regression vs stage-3: no undocumented
features added, documented openings/features retained. Verified no-arg
`uv run python sculpt.py` writes candidate.gltf = rounds/stage-5.gltf.
Awaiting re-judge.

## Judge reviews

# Independent judge — 85000899 (az4-2 Pinal)

Judge did not sculpt this model. Evidence: nomination inventory form / Section 7 text and photo in cache-az4-2, render of candidate.gltf, README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: steep Tudor gables intersect messily and half-timbered stucco gable ends with vertical board framing are absent
footprintProblem: none

## Critique
Irregular one-storey mass, bellcast porch roof on flared post pairs, chimney, triangular dormer and rear hip-roof U wings are recognisable; shingle/stucco palette plausible. Offset south gable, shiplap wing end and three eight-light rear windows are only partly legible, and roof planes overlap with stray lines. Nearest footprint score 32.0, 126m2, identity_held; rear wings modelled inside the rectangle may exceed the true main-block footprint.

## Regression / detail check
Stage 3 = candidate. Gable/porch complexity is evidence-based but intersections regressed in cleanliness; dormer present, no statue/spire confusion.

## Re-judge — stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination Section 7 / inventory form and Photos PDF from cache (cache-az4-0 for 02000xxx, cache-az4-2 for 8500xxxx), candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered with pipeline/render_gltf_png.py plus multi-angle check, compared with rounds/stage-3.gltf. Renderer is tan/texture-blind; materials scored from sculpt.py palette/README. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3/3.5/3/3 = 3.20
Verdict: HELD
Largest discrepancy: steep Tudor gable intersections and rear U-wing windows remain messy/bowtie-sharded
footprintProblem: none

### Critique
One-storey irregular Tudor Revival house with steep double-pitched bellcast porch roof on flared post pairs, offset south gable, chimney between wing/main, shiplap wing end, half-timber verticals following gable triangles, rear hip-roof U wings with large windows, side entry steps and triangular dormer. Stucco/shingle palette plausible; identity_held score<34 and rear wings inside rectangle cap confidence.

### Regression / detail check
Regression vs stage-3: valley-clipping and half-timber/shiplap are documented, porch slope clean; gable complexity still creates stray planes. Detail check: chimney/dormer present, no spire/signage invented.
