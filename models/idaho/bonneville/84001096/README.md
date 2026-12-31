---
nrhp_ref: '84001096'
name: Montgomery Ward Building
state: idaho
county: bonneville
city: Idaho Falls
address: 504 Shoup Ave.
gers_id: bec41d8a-e0c6-4f3f-b8ea-419272ed3965
overture_version: 2
status: finished
held_reason: null
lon: -112.0385783
lat: 43.4930723
eave_height_m: 9.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001096.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001096.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001096
sculpt: sculpt.py
anchor:
  lon: -112.0385783
  lat: 43.4930723
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004eae731d74025cc0d4a8763c1cbf454038b5d8927a025cc07e7ece9321bf45400e19ea0b7c025cc0e5b10bab1dbf4540ac996b8775025cc0e2067c7e18bf45404eae731d74025cc0d4a8763c1cbf4540
  bbox:
  - -112.0388212
  - 43.492935
  - -112.0383371
  - 43.4932122
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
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

# 84001096 — Montgomery Ward Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1928-29 two-story steel/brick Montgomery Ward, orange/burnt-red veneer, plain metal cornice attic vents concrete surrounds, soldier/stretcher attic, concrete cornice, south eleven bays Chicago windows outset pilasters concrete capitals, brown trim, diamond transoms (plain dark, no diamond/X), flat relieving arches oversized keystones, storefront canopy/tile. Photo from west.

## Match decision

Point-in-footprint score90, 36.6x15.1m rectangle; Designed Life neighbour 13.2m rejected.
Candidate score 90.0, dist 0.0m, area 538.9m2, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-112.0385783, 43.4930723), never the NRHP point [-112.03863647399999, 43.49303542900003].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 36.6x15.0 m on footprint axes (u at 151deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star/diamond muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers as documented;
   lettering not modelled.

Heights eave 9.2 m / total 10.0 m from nomination stories/dimensions and photo proportion.
Wall [0.58, 0.32, 0.2, 1], roof [0.28, 0.26, 0.24, 1], accent [0.8, 0.72, 0.58, 1], texture brick — documented material colours, wall baseColorFactor readable.
Gaps: Transom pattern omitted plain; canopy slab. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 84001096 Montgomery Ward Building

Independent critical judge (did not sculpt this model). Stage-3 candidate rendered
at 4 rotations (0/90/180/270) and compared against the nomination Section 7 text
and Photos sheet in cache-tranche2-9, plus sculpt.py geometry/materials (the
painter renderer's ordering hides some openings behind wall triangles, so opening
counts were verified from geometry calls). No sculpt.py/README edits.
Pass bar: mean>=3.5, no category<3, footprint>=3; too-big/unsure-match footprint capped at 2.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Attic vents, soldier/stretcher attic band, oversized keystones and diamond transoms are absent, and the cornice is only a plain band.
footprintProblem: none

Two-story 36.6x15.0 m point-in-footprint orange/burnt-red brick block with eleven south Chicago-window bays between outset pilasters, storefronts under a canopy, west bays and concrete bands matches the west photo well.
