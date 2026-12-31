---
nrhp_ref: '82000337'
name: Ake, F. P., Building
state: idaho
county: elmore
city: Mountain Home
address: 106-72 Main St.
gers_id: 577bb865-bbce-443f-957b-3f1619a1fe0b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.6938577
lat: 43.1309138
eave_height_m: 4.7
total_height_m: 5.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000337.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000337.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000337
sculpt: sculpt.py
anchor:
  lon: -115.6938577
  lat: 43.1309138
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b9196ec067ec5cc037b68df5c39045402368cc246aec5cc061b13cfec1904540dcd5abc868ec5cc01c6d0b85be90454072874d6466ec5cc0f1715c7cc0904540b9196ec067ec5cc037b68df5c3904540
  bbox:
  - -115.6939785
  - 43.1308142
  - -115.6937495
  - 43.1309802
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000337 — Ake, F. P., Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.


## Evidence (Section 7 read; nomination photos viewed)

1916 Tourtellotte & Hummel stone storefront row: Ake is 50 ft frontage (double storefront left, single right, doors 3rd-5th of row), rough uncoursed stone with finely dressed stone-block facade, smooth pilasters with narrow capitals at mezzanine-light level, long narrow lateral coffer rectangles above (long over double, shorter over single), transomed doors, mezzanine bands, flat cornice. Photo viewed from southwest: low flat-parapet row, canopy, plate glass.

## Match decision

Nearest candidate 12.8 m (score 27.2), 183.7 m2 13.8x13.5 m, frontage close to documented 15.2 m - assumptive match flagged; adjacent strip footprints 318ccbfb/b444b71a overlap the row and were rejected as neighbouring storefront slices, 635daa33 is a separate block NE. Row segmentation in Overture is ambiguous, hence assumptive.
Anchor = footprint ring vertex-mean (-115.6938577, 43.1309138), never the NRHP point
(-115.69402656899996, 43.13075028900005). Chosen candidate score 27.2, dist 12.8 m,
area 183.7 m2, evidence ['dist 12.8m'].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.6x13.5 m block on footprint axes (u at 29°), roof/tower massing per nomination.
2. Openings/features: doors/windows per Section 7/photos, offset from model centre.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 4.7 m / total 5.15 m from nomination form, documented dimensions
and photo proportion. Wall [0.72, 0.66, 0.56, 1], roof [0.45, 0.42, 0.38, 1], accent [0.85, 0.8, 0.7, 1], texture stone.
Gaps: Only facade is documented surviving in part; depth from footprint. Canopy is later, modelled shallow. Mapillary not used — NPS text/photos were sufficient.

## Fix note

Stage-5 fix (2026-12-30): documented 50 ft (15.2 m) double+single frontage on the -v face (photo from southwest) instead of near-square slab; flat roof recessed behind parapet walls with coping and crest blocks over pilasters; coffer rectangles as outset frames, pilaster capitals, marble bases, plain dark plate glass/mezzanine; later canopy shrunk to a thin shallow slab over the single front only, seated on brackets, so it no longer hides the facade. Match remains assumptive (12.8 m, ambiguous row segmentation) — footprint identity not claimed fixed.
Rounds now include `rounds/stage-5.gltf` (= candidate).

## Judge reviews

# Independent judge — 82000337

Independent critical judge (did not sculpt this model). Rendered rounds/stage-3.gltf at
4 rotations and compared against nomination Section 7 text and photos in the
cache-tranche2-3 evidence cache, plus the match record in README.md. Note: the
renderer's painter ordering/outlines and texture-based wall material obscure some
openings and wall colour; materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE
constants, openings from geometry calls. X/star outlines in the render are
triangulation/mullion artefacts, not scored as window design.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Assumptive match: nearest footprint 12.8 m away in an ambiguously segmented storefront row, modelled as a near-square slab-roofed block; facade detail is largely hidden behind the later canopy.
footprintProblem: unsure-match

Double+single storefront, mezzanine lights, pilasters, coffer rectangles and flat cornice are present in code/render, and stone palette is right, but footprint identity is not established.
Final scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: Assumptive match unchanged: nearest footprint 12.8 m away in an ambiguously segmented storefront row, so footprint identity is not established despite the corrected 15.2 m frontage, recessed parapet roof and seated canopy.
footprintProblem: unsure-match
