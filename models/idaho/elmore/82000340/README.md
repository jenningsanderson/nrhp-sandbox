---
nrhp_ref: '82000340'
name: McGinnis, J. S., Building
state: idaho
county: elmore
city: Glenns Ferry
address: 1st and Commercial Sts.
gers_id: 61a4a3d7-0ce7-4016-bf75-2fd0b843c705
overture_version: 4
status: finished
held_reason: null
lon: -115.3005354
lat: 42.9540453
eave_height_m: 4.9
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000340.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000340.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000340
sculpt: sculpt.py
anchor:
  lon: -115.3005354
  lat: 42.9540453
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000012ff0b5f3ad35cc0daad65321c7a4540c48c3a843bd35cc0d7677341227a4540bc1fb75f3ed35cc09c3b5519217a4540d5f1f33a3dd35cc09f81470a1b7a454012ff0b5f3ad35cc0daad65321c7a4540
  bbox:
  - -115.300682
  - 42.9539502
  - -115.3004377
  - 42.9541704
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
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

# 82000340 — McGinnis, J. S., Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.


## Evidence (Section 7 read; nomination photos viewed)

One-story concrete McGinnis Building with brick-veneer facade and concrete trim: three shops 50 ft deep, one double-wide, in 70 ft quadrisected frontage; brick pilasters with plain concrete capitals and dropped tabs, centered inset entries in single fronts, plate-glass display windows, mezzanine strips, row of four narrow lateral outset-header rectangles above, two outermost bays low-peaked pediment-like parapet forms with concrete coping. Photo viewed from east at SW corner of First & Commercial.

## Match decision

Nearest 18.9 m (score 21.1) but dimensions are decisive: 21.3x14.7 m = documented 70x50 ft almost exactly - assumptive-by-distance, high dimensional confidence. Rejected 117 m2 block north and 1185/1138 m2 merged blocks east/west.
Anchor = footprint ring vertex-mean (-115.3005354, 42.9540453), never the NRHP point
(-115.30068289599996, 42.954312336000044). Chosen candidate score 21.1, dist 18.9 m,
area 312.7 m2, evidence ['dist 18.9m'].

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.2x14.7 m block on footprint axes (u at 106°), roof/tower massing per nomination.
2. Openings/features: doors/windows per Section 7/photos, offset from model centre.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 4.9 m / total 5.5 m from nomination form, documented dimensions
and photo proportion. Wall [0.55, 0.34, 0.26, 1], roof [0.4, 0.37, 0.34, 1], accent [0.82, 0.76, 0.66, 1], texture brick.
Gaps: Rear/side openings not documented; kept blank rather than inventing a grid. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 82000340

Independent critical judge (did not sculpt this model). Rendered rounds/stage-3.gltf at
4 rotations and compared against nomination Section 7 text and photos in the
cache-tranche2-3 evidence cache, plus the match record in README.md. Note: the
renderer's painter ordering/outlines and texture-based wall material obscure some
openings and wall colour; materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE
constants, openings from geometry calls. X/star outlines in the render are
triangulation/mullion artefacts, not scored as window design.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Flat slab roof/parapet overhang is heavier than the photo cornice and the low-peaked pediment parapets are barely legible; rear/sides blank.
footprintProblem: none

70x50 ft plan matches documented dimensions almost exactly; three shops (one double-wide) with inset entries, plate glass, mezzanine strips, pilasters and four outset-header rectangles match the east photo.
