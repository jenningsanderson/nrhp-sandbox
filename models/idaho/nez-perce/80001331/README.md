---
nrhp_ref: '80001331'
name: First Lapwai Bank
state: idaho
county: nez-perce
city: Lapwai
address: 302 W. 1st St.
gers_id: 22f2bc6d-7fef-4fde-ae4a-ca33643d55ea
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.80647267500001
lat: 46.403384599999995
eave_height_m: 3.7
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001331.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001331.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001331
sculpt: sculpt.py
anchor:
  lon: -116.80647267500001
  lat: 46.403384599999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001c5b74579b335dc0dc4f21b2a33347402c5b35199f335dc05f002bd1a3334740d873e3279f335dc0e9656f84a0334740fe13b7659b335dc066b56565a03347401c5b74579b335dc0dc4f21b2a3334740
  bbox:
  - -116.8065891
  - 46.4033324
  - -116.8063563
  - 46.4034368
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 1.0
  footprint_fit: 1.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001331 — First Lapwai Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge. No judge scores claimed.
Match confidence: medium-low (assumptive reassignment).

## Evidence (Section 7 read; Photos PDF viewed)

1909 one-story frame/concrete bank, shingled hip-and-ridge roof overhanging filled eaves, faces east, inset entry porch right of center with horseshoe/'Islamic' corbelled arch + tall keystone, pebble-concrete spandrels/pilasters/frieze, two large 24-light-over-single-pane windows left of facade, corner pilasters. Roof tepee lost (not modeled). Photos from southeast/east + pre-1936 northeast with tepee.

## Match decision

Rejected nearest 8f274ad3 (24.7 m, 17.4x8.6 m south block, east facade too narrow vs photo) for 22f2bc6d (25.0 m, 17.6x11.1 m north side of 1st St, east facade width matching photo two-window+porch rhythm); assumptive flagged, confidence medium-low. Rejected merged 4f27516a and small blocks.
Anchor = footprint ring vertex-mean (-116.80647267500001, 46.403384599999995), never the NRHP point
(-116.80650079299994, 46.40310881600004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.6x11.1 m model on footprint axes (u at 0°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept sparse, no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 3.7 m / total 6.0 m from nomination form, documented
dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.78, 0.7, 0.58, 1], roof [0.4, 0.35, 0.3, 1], accent [0.55, 0.45, 0.35, 1], texture wood.
Gaps: North-side placement is the key uncertainty; arch modeled as arched opening+keystone block. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so documented wall colour reads without texture, floating elements seated, merged/complex/unsure models kept inset at documented scale; FOOTPRINTS/anchor unchanged. IDENTITY HELD/unproven: remodelled as documented near-square bank inset at east end of assumptive footprint (west remainder demoted low/offset, not bank mass): east two large shop windows + inset corbelled horseshoe-arch porch with pebble spandrels/keystone, south two large + entry, north three small, west two small + entry, NW chimney seated, corner pilasters/frieze. Placement/axis remain unproven. Stage-5 = candidate, verified no-arg run; `rounds/stage-5.gltf` is the candidate copy. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Independent judge — 80001331

Independent critical judge (did not sculpt this model). Rendered stage-3 in
4 rotations (az0/90/180/270) and compared against nomination Section 7 text
and Photos sheet in cache-tranche2-5, plus the match record in README.md.
Renderer painter ordering/default wall colour obscure some openings, so
materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings from
geometry calls. Pass bar: mean>=3.5, no category<3, footprint>=3; merged/
complex/assumptive footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 2/2/2/3/1 = 2.00
Verdict: HELD
Largest discrepancy: Assumptive reassignment across 1st St to a 17.6x11.1m E-W footprint 25m from the NRHP point: photos/text show a near-square bank whose east facade and similar south side each carry two large windows plus entry, but the model is an elongated 17.6m-deep block with the facade on its short east end, south side three windows/no rear door, north two windows not three, west blank not two windows+entry, and chimney inset not at the NW corner.
footprintProblem: unsure-match

East rhythm (two windows left, arched entry right of centre), corner pilasters, frieze band, hip roof and steps are present in miniature, but the horseshoe arch is a flat arched window not an inset corbelled porch with pebble spandrels/keystone, windows are undersized, and identity/placement/axis are unproven. Roof tepee correctly omitted as lost.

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

Final scores: 3/4/3/3/1 = 2.80
Verdict: HELD
Largest discrepancy: Identity unproven: assumptive reassignment across 1st St to a 17.6x11.1m footprint 25m from the NRHP point; the near-square bank is inset at its east end with a demoted west remainder, but placement/axis remain unproven, so footprint fit is capped at 1.
footprintProblem: unsure-match

Regression check vs stage-3 (2.00): improved as a model, still held on identity. East two large windows plus inset horseshoe-arch porch with pebble spandrels/keystone, south two-plus-entry, north three, west two-plus-entry and NW chimney now match text/photos; arch detailing is crude blocks. Roof tepee correctly omitted as lost.
