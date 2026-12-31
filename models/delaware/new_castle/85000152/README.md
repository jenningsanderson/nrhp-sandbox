---
nrhp_ref: '85000152'
name: Keil, Max, Building
state: delaware
county: new_castle
city: Wilmington
address: 700 N. Market St.
gers_id: 9a95758d-63b7-4734-9927-9ce19799cafe
overture_version: 1
status: finished
lon: -75.5494291
lat: 39.7426437
eave_height_m: 11.6
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000152.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000152.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000152
anchor:
  lon: -75.5494291
  lat: 39.7426437
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e0be695526e352c0707033260edf4340906802452ce352c079c48d0013df4340727acd612de352c0e0dd25cc0fdf43409e56766627e352c06616a1d80adf4340e0be695526e352c0707033260edf4340
  bbox:
  - -75.5496449
  - 39.7425185
  - -75.5492147
  - 39.7427674
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000152 — Keil, Max, Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf`. Rounds stage-1 massing, stage-2 openings, stage-3 materials/refinement (= candidate), pending independent judge; status held.

## Evidence
700 N Market (nomination; NPS point layer swaps 700/712 between 85000152/53): two mid-late-19c 4-story Italianate buildings combined, 1938 Art Moderne facade, described 3-story single-bay, rectangular brick; Market plate-glass display, black terra-cotta foundation curving to central recessed doorway; floors 2-3 peach terra-cotta tile, large central rectangular window (corrugated fiberglass), curved metal canopy milk-glass below; flat roof parapet. 7th St stucco grey (terra-cotta ~1/4), 1st + most 2nd windows bricked, 3rd 2/2 double-hung lug sills segmental arches, bracketed cornice. Photo p1 corner: blank tiled Market front with 700 numerals, long 7th side shopfronts.

## Match decision
DISTINCT from 85000153 (712). REASSIGNED by nomination address/parcel: named 9a95758d score58.9 (in 85000153 candidate list) dist0.2 to that point, 441m2; 12.3m front=40ft, 35.5m depth=114.8ft, parcel .11ac. Top-for-this-ref d36ae1ac is at 712 area (point layer swapped) rejected; Braunstein 405e012d 652m2 overlapping merged rejected. Identity confident on dims+name+corner.
Chosen GERS 9a95758d-63b7-4734-9927-9ce19799cafe; area(s) [441.0] m2, Overture height(s) [None]. Anchor = footprint ring vertex-mean (-75.5494291, 39.7426437), unverified. No Mapillary used.

## Model / stages / heights
1. Massing rooted in footprint (u depth ESE at -28°, v along front). 2. Openings/features per Section 7/photos. 3. Materials/trim/cornice refinement.
Heights eave 11.6 m, total 12.2 m from storeys/photo proportions (Overture height noted above where present).
Uncertainties: unseen/rear elevations follow documented rhythm; inferred internal splits (penthouse/wing/annex) labelled in sculpt.py; lettering/signage not modelled; curved storefronts/canopies approximated straight.

## Stage-5 fix (HELD, judge NJ26 3.5, materials 2.5)
Palette split per nomination/photo: peach terra-cotta tile (ashlar tile-grid texture) only on the Market front and the terra-cotta quarter of Seventh Street at the Market corner; grey stucco overlay on the remaining ~3/4 of the Seventh Street facade and full north/rear elevations (ROOF colour repurposed as stucco grey, flat roof slab in dark accent). Invented facade edge bands and unevidenced regular north-elevation windows removed; bracketed cornice added on Seventh Street; canopy/storefront/segmental-arched third floor retained. Numerals/tile lettering not modelled. Candidate = rounds/stage-5.gltf (cmp verified), render checked; status remains held pending re-judge.

## Judge reviews

# Judge — 85000152 Keil, Max, Building, 700 N. Market St. (separate critical judge NJ26)

Final scores: 4.0/3.5/3.0/2.5/4.5 = 3.5
Verdict: HELD
Largest discrepancy: Whole building is peach brick-textured, but only the Market front is peach terra-cotta tile — the long Seventh Street facade is mostly grey stucco.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: confident and distinct from 85000153 (712) — corner parcel, 12.3 m front x 35.5 m depth matches 40 ft x 114.8 ft, photo shows blank tiled Market front with 700 numerals and long Seventh Street shopfronts; NPS point swap correctly rejected. Massing, plate-glass front with central recessed door, large central upper window, canopy, Seventh Street shopfronts, segmental-arched third-floor windows and near-blank second floor follow text/photo. Deductions: materials palette fails on the largest elevation (peach brick texture everywhere vs peach tile front / grey stucco side, terra-cotta only ~1/4 of Seventh Street), curved canopy and curving storefront are straight boxes, tile grid/numerals absent, invented facade edge bands, and regular north-elevation windows are unevidenced. Mean reaches 3.5 but materials below 3 holds it; fix side-elevation palette/texture first.

## Re-judge NR23 (independent, stage-5; candidate.gltf cmp-identical to rounds/stage-5.gltf)
Re-judge scores: 4.0/3.5/3.0/3.5/4.5 = 3.7
Verdict: PASS
Largest discrepancy: Curved canopy and curving recessed storefront are straight boxes, and the 700 numerals / tile lettering are absent.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Identity: confident, distinct from 85000153 (712) — corner parcel, 12.4 m front x 35.5 m depth (~440 m2 vs 441 m2 footprint) matches 40 ft x 114.8 ft, photo shows blank tiled Market front with 700 numerals and long Seventh Street shopfronts. Stage-5 fixes verified, no regression: peach terra-cotta (ashlar tile texture, wall palette) now only on Market front and the Market-corner quarter of Seventh Street, grey stucco overlay (roof palette repurposed) on the remaining ~3/4 of Seventh Street plus north/rear, invented edge bands and unevidenced north windows removed, bracketed cornice added on Seventh Street, black terra-cotta base retained. Materials scored from sculpt.py palette, not the flat render. Remaining deductions: central upper window is dark glazing vs corrugated fiberglass, cream parapet band runs all elevations, canopy is a straight milk-glass slab, north/rear grey stucco is inferred.
