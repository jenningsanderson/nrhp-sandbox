---
nrhp_ref: '98001040'
name: Krenz-Kerley Trading Post
state: arizona
county: coconino
city: Tuba City
address: E. side of Main St.
gers_id: 97d51025-2da9-4808-a1fe-3594f2c85434
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.2394125
lat: 36.1314225
eave_height_m: 4.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001040.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001040.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001040
sculpt: sculpt.py
anchor:
  lon: -111.2394125
  lat: 36.1314225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000a6f512be52cf5bc045f872fad510424093c6681d55cf5bc0633f30ecd5104240289d483055cf5bc0cc0e4cc9cd104240b97d456d51cf5bc0851acfb1cd104240a79f26e950cf5bc07e512745d01042408f5d58ed50cf5bc00b2eb18dd31042404d3d1c6e51cf5bc05d3a41f6d5104240a6f512be52cf5bc045f872fad5104240
  bbox:
  - -111.2395745
  - 36.1312773
  - -111.2393134
  - 36.1315301
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.5
  - 4.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98001040 — Krenz-Kerley Trading Post

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix candidate awaiting independent re-judge (see JUDGE.md for stage-3 scores/verdict).

## Evidence (text+photos)

Section 7 + photo viewed: Krenz-Kerley Trading Post 1915 Colonial Revival, 1 story + full basement, semi-cut irregularly coursed limestone, rectangular 87.5x33 ft long axis N-S, hip roof medium pitch exposed rafters wood shingles, north+south ridge dormers, 2/2 double-hung windows, basement 2-light windows, west elevation symmetrical central transomed double door flanked by 4 windows each side, entry ~4 ft above grade 5 concrete steps stone balustrade, later library/laundry use, chimney in photo.

## Match decision

Chosen GERS `97d51025-2da9-4808-a1fe-3594f2c85434` v2, score 24.0, dist 16.0 m,
area 620.9 m², sources OpenStreetMap, candidate name Tuba City Public Library.
Nearest 'Tuba City Public Library' 620.9 m2 at 16.0 m: nomination records later library use, length 27.9 m matches 87.5 ft, but width/area far exceed 33 ft plan - footprint merges historic block + later library addition. Modelled historic block on west strip + lower addition, flagged merged. Tuba Trading Post GERS at 130 m is the other trading post, rejected (duplicate-GERS trap).
Identity: identity_held: merged library footprint, historic strip inferred.
Anchor = footprint ring vertex-mean (-111.23941250, 36.13142250), never the NRHP point
(-111.23974882299996, 36.131452280000076).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -90.84°,
   u -11.9..16.0 m, v -14.3..9.0 m), roof form per evidence;
   cross-gables kept as intersecting legs where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (never bbox),
   porches attached to modelled walls and legible.
3. Refinement: bands/cornices, chimneys/dormers only where evidenced, signage
   bands (lettering not modelled), steps/rails/piers as documented.
5. Fix round (judge largest discrepancy): historic 87.5x33 ft block now dominant: later addition shortened/lowered (2.6 m, set back at both ends), dormers centred on long west+east ridge slopes (not short ends), transom band over double door; 8-window symmetry preserved.
   Regression vs stage-3 render-checked; no irregular/overlapping openings added.

Palette wall [0.62, 0.56, 0.46, 1] / roof [0.36, 0.3, 0.24, 1] / accent [0.28, 0.24, 0.2, 1], texture stone —
from evidence materials, not generic tan. Heights eave 4.4 m / total
7.2 m. Historic eave 4.4/hip total 7.2 m raised 1-story+basement + photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow documented rhythm. Mapillary not used — NPS evidence as labelled above.

## Judge reviews

# Judge review - 98001040 Krenz-Kerley Trading Post

Separate critical judge (not the sculptor), tranche az6-2. Compared candidate.gltf render and sculpt geometry against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Identity caps applied honestly per README identity_held flags.

Scores: 3/4.5/3.5/4/2.5 = 3.50
Verdict: HELD
Largest discrepancy: merged Tuba City Public Library footprint (620.9 m2) modelled as historic block plus an equal-length later addition, versus the documented 87.5x33 ft trading post
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Section 7 + photos: 1-story plus full basement, semi-cut irregularly coursed limestone, 87.5x33 ft rectangle, medium hip roof with exposed rafters and wood shingles, north+south ridge dormers, 2/2 windows, basement windows, symmetrical west elevation with central transomed double door flanked by four windows each side, raised entry with five steps and stone balustrade. Historic strip dimensions, symmetrical elevation, basement windows, steps, brackets and limestone palette are excellent; dormers are placed at the ends rather than on the long ridge slopes and the addition dilutes the historic mass.

Regression/detail: eight-window symmetry exact and regular; dormers/chimney present but dormer placement wrong. Held on merged footprint.

## Re-judge after stage-5 fix - 98001040

Separate critical re-judge (not the sculptor/fixer), tranche az6-2. Rendered candidate.gltf (byte-identical to rounds/stage-5.gltf) and rounds/stage-3.gltf, compared against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Identity caps applied honestly per README identity_held flags.

Final scores: 4/4.5/4/4/2.5 = 3.80
Verdict: HELD
Largest discrepancy: merged Tuba City Public Library footprint (620.9 m2): historic 87.5x33 ft strip within it is inferred and the later addition, though lowered, remains part of the modelled mass
footprintProblem: merged

Stage-5 makes the historic block dominant: later addition shortened, lowered to 2.6 m and set back at both ends; north+south dormers centred on the long ridge slopes rather than the short ends; transom band over the central double door; eight-window symmetrical west elevation, basement windows, raised entry with steps/balustrade, exposed rafters and semi-cut limestone palette all match Section 7 and photos. Form scores are strong.

Regression/detail: eight-window symmetry exact and regular vs stage-3, dormer placement corrected, chimney present, no signage invented. Held on the unchanged merged-footprint identity cap: footprint fit below 3.
