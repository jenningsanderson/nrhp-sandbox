---
nrhp_ref: '82000385'
name: Mountain Home Hotel
state: idaho
county: elmore
city: Mountain Home
address: 195 N. 2nd, West
gers_id: 5982284b-43c1-409f-bfe8-835c665160b4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.6963404
lat: 43.1306016
eave_height_m: 9.7
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000385.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000385.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000385
sculpt: sculpt.py
anchor:
  lon: -115.6963404
  lat: 43.1306016
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002c103d2993ec5cc0e94317d4b79045404a5d328e91ec5cc05d5320b3b39045401d75745c8dec5cc0d21bee23b7904540fe277ff78eec5cc05f0ce544bb9045402c103d2993ec5cc0e94317d4b7904540
  bbox:
  - -115.696482
  - 43.130484
  - -115.696128
  - 43.130715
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

# 82000385 — Mountain Home Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.


## Evidence (Section 7 read; nomination photos viewed)

1910 Mountain Home Hotel (Bengoechea Block): three-story rectangular brick-and-stone commercial building, Second Renaissance/Romanesque detail, inset front/side entries under stone arches with keystones, inset corner entrance behind square stone column, stone quoins, segmental arches over second/third-story windows, corbelled brick cornice, octagonal cupola and half-circle parapet with name/date, first-floor plate-glass storefront with mezzanine lights. Photo viewed from east.

## Match decision

Chosen 5982284b 28.7 m, 382 m2 24x16 m, Overture height 8.0 m consistent with 3 stories - assumptive (just beyond 25 m) but convergent; rejected named Anchustegui Pelota Court west (wrong identity) and 'etc. Mountain Home' 235 m away (name-sim only).
Anchor = footprint ring vertex-mean (-115.6963404, 43.1306016), never the NRHP point
(-115.69649636599996, 43.13023817100003). Chosen candidate score 11.3, dist 28.7 m,
area 382.1 m2, evidence [].

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.8x16.0 m block on footprint axes (u at 29°), roof/tower massing per nomination.
2. Openings/features: doors/windows per Section 7/photos, offset from model centre.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 9.7 m / total 12.4 m from nomination form, documented dimensions
and photo proportion. Wall [0.56, 0.36, 0.28, 1], roof [0.4, 0.37, 0.34, 1], accent [0.82, 0.76, 0.64, 1], texture brick.
Gaps: Cupola position from photo/roofline; parapet lettering not modelled. Mapillary not used — NPS text/photos were sufficient.

## Fix note

Stage-5 fix (2026-12-30): front = +u narrow east face (photo from east) with three paired segmental-arched bays per upper floor (not a six-bay grid), two storefront bays with mezzanine flanking inset arched entry, square corner column, stone quoins, corbelled cornice with dentils; long -v side sparse upper windows; half-circle name parapet rebuilt as a vertical half-disc seated on the front cornice (lettering not modelled), octagonal cupola behind it; plain dark sash. Match remains assumptive at 28.7 m.
Rounds now include `rounds/stage-5.gltf` (= candidate).

## Judge reviews

# Independent judge — 82000385

Independent critical judge (did not sculpt this model). Rendered rounds/stage-3.gltf at
4 rotations and compared against nomination Section 7 text and photos in the
cache-tranche2-3 evidence cache, plus the match record in README.md. Note: the
renderer's painter ordering/outlines and texture-based wall material obscure some
openings and wall colour; materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE
constants, openings from geometry calls. X/star outlines in the render are
triangulation/mullion artefacts, not scored as window design.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Invented regular six-bay front/side window grid vs the photo's paired bays, half-circle name parapet rendered as a flat disc on the roof, and assumptive match at 28.7 m.
footprintProblem: unsure-match

Three-story brick massing, plate-glass storefront with mezzanine, segmental-arched upper windows, corner quoins, corbelled cornice band and octagonal cupola are present.
Final scores: 4/3/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Assumptive match at 28.7 m caps footprint fit despite paired bays and vertical half-circle parapet fixes; ground floor reads as one wide storefront rather than the photo's paired storefronts with arched entry.
footprintProblem: unsure-match
