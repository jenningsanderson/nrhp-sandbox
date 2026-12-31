---
nrhp_ref: '89000137'
name: US Post Office--Wallace Main
state: idaho
county: shoshone
city: Wallace
address: 403 Cedar St.
gers_id: dc344914-c364-49ef-8a9c-d3b78a2967f1
overture_version: 2
status: finished
held_reason: null
lon: -115.926625
lat: 47.472665425
eave_height_m: 5.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000137.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000137.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000137
sculpt: sculpt.py
anchor:
  lon: -115.926625
  lat: 47.472665425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b7f52e3949fb5cc021f5e85784bc4740dc9bdf3051fb5cc016eb0a6c84bc4740faf9a53451fb5cc03bfb6fca81bc47409b7e3feb50fb5cc0a63b99c981bc4740a19a37f350fb5cc0f0d12c1a7cbc474086dbebee4bfb5cc03898970d7cbc47409e1dbaea4bfb5cc012e456f77ebc4740f2b1bb4049fb5cc06ce7a0f07ebc4740b7f52e3949fb5cc021f5e85784bc4740
  bbox:
  - -115.9268314
  - 47.4725358
  - -115.9263442
  - 47.4727912
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000137 — US Post Office--Wallace Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge. No judge scores claimed.
Match confidence: high (exact name, L footprint).

## Evidence (Section 7 read; Photos PDF viewed)

Classical Revival post office, buff brick, sandstone trim, flat tar roof, raised basement. South front: projecting three-bay central salient rising above single-bay end wings, centered entry with 5 concrete steps, double doors, 10-light transom, flanking 10/15 sash, wings 6/6 sash; loading dock east set back 47 ft opening front with marquee, two-story rear/east wing (part mid-1960s) three bays 2/4 sash; west facade 1+4+3 bays; square chimney east. Photos front/side with dock canopy right.

## Match decision

Chosen dc344914 (name 'Wallace Post Office', L-shaped 36.7x28.2 m) by exact-name identity and L form (main block west, dock/rear wing east-north), rejecting nearer unnamed blocks c754cafe/46c707b6/0ab396fb/0b5eb9ae west/south (neighboring Cedar St buildings, no dock L). NRHP point is offset west of the named footprint. Main block modeled at front-block scale; dock/rear wing secondary, addition demoted.
Anchor = footprint ring vertex-mean (-115.926625, 47.472665425), never the NRHP point
(-115.92806923599994, 47.47240362000008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.1x19.3 m model on footprint axes (u at 0°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept sparse, no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 5.2 m / total 7.4 m from nomination form, documented
dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.82, 0.72, 0.55, 1], roof [0.35, 0.33, 0.3, 1], accent [0.88, 0.84, 0.76, 1], texture brick.
Gaps: Dock opening modeled as recessed dark bay under marquee; rear wing heights from text/photo. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so documented wall colour reads without texture, floating elements seated, merged/complex/unsure models kept inset at documented scale; FOOTPRINTS/anchor unchanged. Central salient now projects 1.6m and rises to 7.4m above 5.55m wings with pilasters/entablature/lanterns/transom and entry on the salient face; rear/east wing articulated with three-bay sash both floors and east windows, west facade 1+4+3 bays, dock marquee on columns with platform, raised-basement band/windows, chimney seated topping at total height. Stage-5 = candidate, verified no-arg run; `rounds/stage-5.gltf` is the candidate copy. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Independent judge — 89000137

Independent critical judge (did not sculpt this model). Rendered stage-3 in
4 rotations (az0/90/180/270) and compared against nomination Section 7 text
and Photos sheet in cache-tranche2-5, plus the match record in README.md.
Renderer painter ordering/default wall colour obscure some openings, so
materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings from
geometry calls. Pass bar: mean>=3.5, no category<3, footprint>=3; merged/
complex/assumptive footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Central salient barely projects/rises above end wings and the two-storey rear/east wing is a huge blank block; west 1+4+3 bay rhythm and dock/rear openings are simplified.
footprintProblem: none

Buff brick/sandstone palette, flat roof, south three-bay front with steps, loading dock with marquee and L-shaped exact-name footprint are right; pilasters/entablature/lanterns and raised basement are crude, chimney overshoots total height.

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

Final scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Flat roof slabs are in pale trim material rather than dark tar composition, and pilasters/entablature/lanterns are crude; central salient, end wings, dock and rear wing otherwise match.
footprintProblem: none

Regression check vs stage-3 (3.40): improved, no regression. Salient now projects and rises above the wings, rear/east wing and west 1+4+3 rhythm are articulated, dock marquee/platform and raised basement read, chimney tops at total height.
