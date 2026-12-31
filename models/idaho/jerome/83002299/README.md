---
nrhp_ref: '83002299'
name: Allton Building
state: idaho
county: jerome
city: Jerome
address: 160 E. Main St.
gers_id: 6d0be489-ac5b-4af1-b846-9da7d90db34b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.5173107
lat: 42.7244562
eave_height_m: 4.4
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002299.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002299.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002299
sculpt: sculpt.py
anchor:
  lon: -114.5173107
  lat: 42.7244562
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000d05fe81123a15cc034c97eccbd5c4540acdff19224a15cc07b8fe9bfbd5c45407628548124a15cc03e20d099b45c4540c856e1e01ca15cc056348c71b45c4540b7da1e181ba15cc0a207e34cb85c4540d0b2936618a15cc0ef004f5ab85c45406b77595d18a15cc0a42df87eb45c4540196e652e15a15cc0f126648cb45c454019856e4015a15cc0163a0a6bbe5c4540f4328ae516a15cc0c8409e5dbe5c4540f4328ae516a15cc0aa69728cbf5c4540a05c099318a15cc00f779a71bf5c454005813a8a18a15cc011e56613bb5c4540eca8c53b1ba15cc05fded220bb5c4540cd1319671da15cc0b6cf74c0bf5c45403684190923a15cc0b09c73a6bf5c4540d05fe81123a15cc034c97eccbd5c4540
  bbox:
  - -114.5178573
  - 42.7242567
  - -114.5169178
  - 42.7246018
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002299 — Allton Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photos viewed (southwest front; northeast rear). 1909 one-story flat-roofed store facing south on Main, 25x60ft, west and north walls exposed lava masonry (west painted white), front and east white pressed-brick veneer, outset brick columns with concrete coping on south/east, display window with later black/white tile surround, east door with transom and wide former warehouse opening and segmental-arch window (plain flat sash), casement windows six panes below/four above, basement with north graded entrance and double door, small shed-roof frame structure at rear.

## Match decision

Merged 2274m2 Main St block outline; documented 7.6x18.3m inset at east lobe by NRHP point/address (160 E Main, east of bank), remainder low plinth, never filled. Rejected eastern 1319m2 block 24m away as neighbouring merged mass. Chosen 6d0be489-ac5b-4af1-b846-9da7d90db34b v2 score 36.2,
dist 3.8 m, area 2274.2 m2. Anchor = footprint ring
vertex-mean (-114.5173107, 42.7244562), never the NRHP point (-114.51687315099997, 42.72441310900007).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: documented-size historic block inset in/rooted on footprint
   (frame u=east, v=north); merged/oversize remainder demoted to low plinth.
2. Openings/features: documented bay rhythm, doors and windows, proud of
   exterior walls (plain flat sash, dark glazing [0.10, 0.14, 0.18]).
3. Refinement: bands, chimneys, porch/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 4.4 m / total 4.9 m from nomination form,
documented dimensions and photo proportion. Wall [0.26, 0.21, 0.18, 1], roof
[0.4, 0.38, 0.36, 1], accent [0.1, 0.14, 0.18, 1], texture stone; wall texture carries
colour, wall baseColorFactor white.
Gaps: Sign lettering/tile pattern not modelled; placement inside merged outline approximate at east lobe.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3 — 83002299 Allton Building

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware (wall texture carries colour), and compared against nomination Section 7 text and Photos sheets in cache-tranche2-21 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 3
- openings/bays: 3
- features: 2
- materials/color: 2
- footprint fit: 2
- mean: 2.40

## Verdict
HELD

## Largest discrepancy
Documented 7.6x18.3m store sits as a small dark block on a ~77m merged-block plinth, and front/east white pressed-brick veneer is modelled in the same dark lava-stone texture as west/north walls.

## footprintProblem
too-big

Flat roof, display front and east door/warehouse opening are present at documented size, but placement inside the 2274m2 merged outline is approximate at the east lobe.

## Fix note
Fix round (stage-5): white pressed-brick veneer on front/east (and painted-white west) made proud 0.22-0.26 m with parapet coping, split from dark lava north wall. Footprint cap is too-big (documented store inset in merged-block outline, remainder low plinth) — placement unchanged.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Documented store is a small block at the east lobe of a ~77 m outline; the remainder plinth overwhelmingly dominates plan and iso views.
footprintProblem: too-big
White pressed-brick front/east and painted-white west now split from dark lava north wall, with flat roof/display front present at documented size. Fix is visible, but placement in the oversize outline remains approximate and the slab dominates, so footprint fit stays capped.
