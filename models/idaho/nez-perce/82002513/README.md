---
nrhp_ref: '82002513'
name: Garfield School
state: idaho
county: nez-perce
city: Lewiston
address: 2912 5th Ave.
gers_id: 385626f5-5dd8-4227-8b4a-71d8da2f5de8
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.9906023375
lat: 46.4153599875
eave_height_m: 8.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002513.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002513.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002513
sculpt: sculpt.py
anchor:
  lon: -116.9906023375
  lat: 46.4153599875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003ce41c2b673f5dc0b5a679c7293547409c035f2c673f5dc05c8fc2f5283547406167afe3643f5dc021d335ee2835474002486de2643f5dc00eaac3c029354740623fd532633f5dc0912cbbbb2935474086a28a2c633f5dc0e304018d2d3547403b0cf7db683f5dc018bc9e9e2d3547404d49d6e1683f5dc0c7e358cd293547403ce41c2b673f5dc0b5a679c729354740
  bbox:
  - -116.9907765
  - 46.4153116
  - -116.9904281
  - 46.4154547
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002513 — Garfield School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge. No judge scores claimed.
Match confidence: medium-high (nearest 7.8 m, form matches).

## Evidence (Section 7 read; Photos PDF viewed)

1910 two-story Colonial Revival school on raised concrete basement, two-story bowed bays either side of parapeted central bay, red brick massive squared grey stucco pilasters, single-light double-hung sash white frames fixed eight-light transoms, double-sloped hipped roof well past walls enclosed white eaves, outset one-story porch massive columns ground entrance, slant bay above porch pent roof figure-four brackets, segmental-arch lintels central/rear bays. Photos from north/northeast: bowed window bays, central porch, parapet crest.

## Match decision

Chosen 385626f5 v4 (score 32.2, 7.8 m, 26.7x15.8 m incl south porch outset) nearest with matching bowed-bay/porch outline; assumptive just below 34. Rejected small south blocks 07dab1ea/6899cd8d (porch/steps scale).
Anchor = footprint ring vertex-mean (-116.9906023375, 46.4153599875), never the NRHP point
(-116.99057981899995, 46.41524123700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.7x13.0 m model on footprint axes (u at 0°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept sparse, no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 8.6 m / total 11.2 m from nomination form, documented
dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.58, 0.32, 0.24, 1], roof [0.38, 0.34, 0.3, 1], accent [0.82, 0.78, 0.7, 1], texture brick.
Gaps: Bowed bays modeled as cylinders segment approximated by cyl; basement windows from photo. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so documented wall colour reads without texture, floating elements seated, merged/complex/unsure models kept inset at documented scale; FOOTPRINTS/anchor unchanged. Unsure-match cap honest. Bowed bays reduced to s.cyl r2.6 seated full-height protruding ~1.1m with sash placed on curved surface (not flat planes on r3.4 cylinders), slant bay above porch with pent roof and figure-four brackets, massive stucco pilasters, rear central bay with segmental-arch sash, porch steps, basement windows. Stage-5 = candidate, verified no-arg run; `rounds/stage-5.gltf` is the candidate copy. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Independent judge — 82002513

Independent critical judge (did not sculpt this model). Rendered stage-3 in
4 rotations (az0/90/180/270) and compared against nomination Section 7 text
and Photos sheet in cache-tranche2-5, plus the match record in README.md.
Renderer painter ordering/default wall colour obscure some openings, so
materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings from
geometry calls. Pass bar: mean>=3.5, no category<3, footprint>=3; merged/
complex/assumptive footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Assumptive match just below threshold (score 32.2); bowed bays are full cylinders protruding ~2.8m with flat window planes, and the slant bay above the porch with pent roof/figure-four brackets is missing.
footprintProblem: unsure-match

Two-storey red-brick school, bowed bays flanking a parapeted central bay, outset columned porch, hipped roof with enclosed eaves and grey pilaster palette read from the north photos; massive stucco pilasters and rear central bay are simplified.

## Final independent re-judge — stage-5

Independent critical judge (did not sculpt this model). Rendered
rounds/stage-5.gltf in 4 rotations (az0/90/180/270) and compared against
nomination Section 7 text and Photos sheet in cache-tranche2-5, plus the
match record in README.md; regression-checked against the stage-3 scores
above. Painter ordering in the renderer clips some openings, so openings
were cross-checked against geometry calls and materials against sculpt.py
palette/material assignments. Pass bar: mean>=3.5, no category<3,
footprint>=3; merged/complex/unsure/identity footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 4/3/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Assumptive match just below threshold (score 32.2), so footprint fit is capped; bowed-bay sash remains narrow and rear/side elevations are sparse.
footprintProblem: unsure-match

Regression check vs stage-3 (3.20): improved, no regression. Bowed bays reduced to ~1.1m projection with sash on the curved surface, slant bay above the porch with pent roof/figure-four brackets, massive stucco pilasters, rear central bay, porch steps and basement windows now read.
