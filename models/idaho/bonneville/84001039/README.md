---
nrhp_ref: '84001039'
name: Hasbrouck Building
state: idaho
county: bonneville
city: Idaho Falls
address: 362 Park Ave.
gers_id: 6763c214-e12a-4296-8b8e-569445390283
overture_version: 1
status: finished
held_reason: null
lon: -112.0407228
lat: 43.4923991
eave_height_m: 8.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001039.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001039.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001039
sculpt: sculpt.py
anchor:
  lon: -112.0407228
  lat: 43.4923991
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a678019b98025cc0d7bd158909bf45404b9af5189b025cc0b3c755760bbf4540bb6070cd9d025cc0331bbf4b04bf45402260634d9b025cc02288f37002bf4540a678019b98025cc0d7bd158909bf4540
  bbox:
  - -112.0408815
  - 43.492262
  - -112.0405643
  - 43.4925373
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

# 84001039 — Hasbrouck Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1895 lava-rock Romanesque Revival, rusticated stone NW front, random lava side walls, flat roof, semicircular legend stone, denticulated cornice, three-bay front, three large second-story segmental-arch windows tall keystones, altered storefront+canopy, rear brick addition to two stories. Photo from west.

## Match decision

Point-in-footprint score90 dist0, 27.9x13.9m; IOOF candidate 23.6m is separate named building (84001090), unnamed 9.1m neighbour rejected.
Candidate score 90.0, dist 0.0m, area 380.9m2, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-112.0407228, 43.4923991), never the NRHP point [-112.04072863699997, 43.492431132000036].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 27.9x13.9 m on footprint axes (u at 61deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star/diamond muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers as documented;
   lettering not modelled.

Heights eave 8.2 m / total 9.0 m from nomination stories/dimensions and photo proportion.
Wall [0.34, 0.3, 0.26, 1], roof [0.25, 0.24, 0.22, 1], accent [0.74, 0.68, 0.58, 1], texture stone — documented material colours, wall baseColorFactor readable.
Gaps: Legend lettering not modelled; canopy as slab. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 84001039 Hasbrouck Building

Independent critical judge (did not sculpt this model). Stage-3 candidate rendered
at 4 rotations (0/90/180/270) and compared against the nomination Section 7 text
and Photos sheet in cache-tranche2-9, plus sculpt.py geometry/materials (the
painter renderer's ordering hides some openings behind wall triangles, so opening
counts were verified from geometry calls). No sculpt.py/README edits.
Pass bar: mean>=3.5, no category<3, footprint>=3; too-big/unsure-match footprint capped at 2.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Lava-rock walls render uniform dark brown-grey, losing the light rusticated stone front in the photo, and the semicircular legend stone is a small disc on the roof edge.
footprintProblem: none

Two-story 27.9x13.9 m point-in-footprint block with three large segmental-arch second-story windows and storefront/canopy on the west front, four arched side windows and denticulated cornice band matches the west photo.
