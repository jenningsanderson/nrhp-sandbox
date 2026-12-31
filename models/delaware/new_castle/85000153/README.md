---
nrhp_ref: '85000153'
name: Keil, Max, Building
state: delaware
county: new_castle
city: Wilmington
address: 712-714 N. Market St.
gers_id: a9ab9781-477e-435a-b2da-6f3a0b750333
overture_version: 1
status: finished
lon: -75.54919723333333
lat: 39.74289898333333
eave_height_m: 11.0
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000153.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000153.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000153
anchor:
  lon: -75.54919723333333
  lat: 39.74289898333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009abcb7d823e352c0837a449616df43401a868f8829e352c00ac270091bdf4340d3495b012ae352c02338899c19df4340f9c1548e24e352c02bd9565815df4340f97c395824e352c084ae8e2d15df43402389b9ff23e352c08af5fc1f16df43409abcb7d823e352c0837a449616df4340
  bbox:
  - -75.5494388
  - 39.7428338
  - -75.5490629
  - 39.7430126
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000153 — Keil, Max, Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf`. Rounds stage-1 massing, stage-2 openings, stage-3 materials/refinement (= candidate), pending independent judge; status held.

## Evidence
712-714 N Market (nomination; NPS point layer swaps 700/712): mid-19c 3-story single-bay Italianate refronted 1936/38 Art Deco/Moderne, rectangular load-bearing brick, single-story rear wing; curving glass display, terra-cotta base, recessed entrance, fluted metal strip + sign over storefront; floors 2-3 peach terra-cotta, parapet, vertical bands both sides, large central structural glass-block window floor 2 (photo: tall grid window spanning upper front, Lucille's sign). Distinct building from 700 (85000152): narrower, mid-block.

## Match decision
DISTINCT from 85000152 (700). REASSIGNED by nomination: named a9ab9781 score45.3 (in 85000152 list) 181.8m2; 5.5m front~19ft parcel, 33.3m depth~110.5ft, .05ac. Top-for-this-ref Braunstein 405e012d at 700 corner rejected (swapped point). Identity confident.
Chosen GERS a9ab9781-477e-435a-b2da-6f3a0b750333; area(s) [181.8] m2, Overture height(s) [None]. Anchor = footprint ring vertex-mean (-75.54919723333333, 39.74289898333333), unverified. No Mapillary used.

## Model / stages / heights
1. Massing rooted in footprint (u depth ESE at -28°, v along front). 2. Openings/features per Section 7/photos. 3. Materials/trim/cornice refinement.
Heights eave 11.0 m, total 11.6 m from storeys/photo proportions (Overture height noted above where present).
Uncertainties: unseen/rear elevations follow documented rhythm; inferred internal splits (penthouse/wing/annex) labelled in sculpt.py; lettering/signage not modelled; curved storefronts/canopies approximated straight.

## Judge reviews

# Judge — 85000153 Keil, Max, Building, 712-714 N. Market St. (separate critical judge NJ26)

Final scores: 4.0/3.0/3.5/3.0/4.5 = 3.6
Verdict: PASS
Largest discrepancy: Regular upper windows are invented on both long party-wall elevations of this narrow mid-block building.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: confident and distinct from 85000152 (700) — narrow 5.5 m front x 33.3 m depth matches the ~19 ft x 110.5 ft parcel, photo shows Lucille's storefront under a tall grid/glass-block window between vertical bands. Three-storey main block plus single-storey rear wing, curving-display approximation, recessed door, fluted strip/sign band, vertical bands, parapet and tall central glass-block window capture the Art Moderne front. Deductions: party-wall windows, flat rather than curving glass, no glass-block grid or lettering. Materials palette: peach wall is right for the terra-cotta front but carries a brick texture and covers all elevations; teal-grey accent reads plausibly as glass block yet also colours the terra-cotta base, which should be darker/peach. Footprint rectangles ~184 m2 vs 181.8 m2. Passes, with party-wall openings and palette as first fix candidates.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
