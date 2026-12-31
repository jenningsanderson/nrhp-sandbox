---
nrhp_ref: '82002511'
name: Amustutz Apartments
state: idaho
county: elmore
city: Glenns Ferry
address: 320 S. Ada St.
gers_id: 1f334a70-51a8-4011-9970-870ad482d013
overture_version: 4
status: finished
held_reason: null
lon: -115.2995389
lat: 42.9503438
eave_height_m: 4.7
total_height_m: 5.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002511.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002511.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002511
sculpt: sculpt.py
anchor:
  lon: -115.2995389
  lat: 42.9503438
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000e9995e622cd35cc06974626aa6794540014f5ab82cd35cc00966f107a8794540ca04b28d2ed35cc0450e1137a77945407e3f90172dd35cc09c10df2ea0794540159b45de28d35cc0bfe0890fa2794540d9ad0a7929d35cc0056d72f8a4794540022a1c412ad35cc06419879fa47945402c7bb71e2ad35cc0dcab45faa37945407885f4ca2bd35cc04d0b033ba3794540c031ba722cd35cc0c377ac63a6794540e9995e622cd35cc06974626aa6794540
  bbox:
  - -115.2997164
  - 42.9502009
  - -115.2993694
  - 42.9504404
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 82002511 — Amustutz Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.


## Evidence (Section 7 read; nomination photos viewed)

Amstutz Apartments (record name Amustutz): L-shaped brick-and-concrete Prairie-style 12-unit building, one full story over tall daylight basement, roughened-stucco basement, concrete sill, polychromatic brick main story, window bands with continuous cast-stone lintel, projecting wooden Prairie eave/cornice, flat parapeted roof, flat-roofed outset entry porches (two west, one north) on squared posts with stepped parapet walls and lateral concrete steps, basement entries under porches, grouped sash with multi-light uppers (broad center, narrow sides), rear frame porches. Photos viewed from southwest and porch detail.

## Match decision

Top candidate score 90 point-in-footprint, 341 m2 L-shaped 11-vertex outline matching documented L plan; decisive margin.
Anchor = footprint ring vertex-mean (-115.2995389, 42.9503438), never the NRHP point
(-115.29956651199996, 42.95033357900007). Chosen candidate score 90.0, dist 0.0 m,
area 341.0 m2, evidence ['point-in-footprint', 'dist 0.0m'].

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.9x21.9 m block on footprint axes (u at 17°), roof/tower massing per nomination.
2. Openings/features: doors/windows per Section 7/photos, offset from model centre.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 4.7 m / total 5.15 m from nomination form, documented dimensions
and photo proportion. Wall [0.58, 0.36, 0.28, 1], roof [0.42, 0.39, 0.35, 1], accent [0.84, 0.78, 0.68, 1], texture brick.
Gaps: L modelled as two bars within outline extents; rear porches simplified, signs not lettered. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 82002511

Independent critical judge (did not sculpt this model). Rendered rounds/stage-3.gltf at
4 rotations and compared against nomination Section 7 text and photos in the
cache-tranche2-3 evidence cache, plus the match record in README.md. Note: the
renderer's painter ordering/outlines and texture-based wall material obscure some
openings and wall colour; materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE
constants, openings from geometry calls. X/star outlines in the render are
triangulation/mullion artefacts, not scored as window design.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Grouped sash with multi-light uppers and rear frame porches are simplified to regular window bands; Prairie eave is a heavy flat slab.
footprintProblem: none

L-shaped plan matches the 11-vertex point-in footprint, tall daylight basement, flat parapeted roof, two west and one north entry porches on squared posts, and brick/stucco palette match text and southwest/porch photos.
