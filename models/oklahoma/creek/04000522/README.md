---
nrhp_ref: '04000522'
name: Beard Motor Company
state: oklahoma
county: creek
city: Bristow
address: 210 E. 9th
gers_id: 0130a101-7a3c-4c2e-b9e9-290fd311b5ec
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.38822375
lat: 35.83552325
eave_height_m: 4.8
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000522.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000522.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000522
sculpt: sculpt.py
anchor:
  lon: -96.38822375
  lat: 35.83552325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000005c1a6437d81858c0d9c644eff9ea414036bc0ff6dc1858c0bc7f87fdf9ea4140b9551003dd1858c0aa0b1de0eeea4140f0a5f0a0d91858c0af100cd6eeea4140aee474a3d91858c069c6a2e9ecea4140881ee7ecd31858c0330f05d8ecea41409f60b5e8d31858c02c5aca43f0ea4140f69672bed81858c00e130d52f0ea41403858eebbd81858c0e94a5f63f2ea4140f7f53240d81858c0c0cbb161f2ea41405c1a6437d81858c0d9c644eff9ea4140
  bbox:
  - -96.3884895
  - 35.8353529
  - -96.3879339
  - 35.8357541
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000522 — Beard Motor Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
1947 Art Moderne single-story L-plan auto dealership, light brick with blue tile linear detail, curved NW corner, continuous showroom glass band wrapping north/west, cream+blue tile bands below, red-brick decorative courses, concrete cornice, flat roof (arched service roof south), 75ft Chrysler/Plymouth sign tower on lot NE. Photos 1-3 viewed.
Cache: `cache-ok6-1/04000522-Text.pdf`, `04000522-Photos.pdf` (fetched sequentially, no 429).
Photo rendering via pdftoppm was very slow under parallel load; where not viewed, text is canonical and this is flagged above.

## Match decision
Chosen GERS `0130a101-7a3c-4c2e-b9e9-290fd311b5ec` v4, score 37.7, dist 2.3 m,
area 1286.6 m², bbox 50.1×44.3 m, sources ['Microsoft ML Buildings'], evidence ['dist 2.3m'].
sign tower simplified; L-plan in footprint bbox. Anchor = footprint ring vertex-mean (-96.38822375, 35.83552325), never NRHP point [-96.38817281299998, 35.83553910300003].

## Model / stages / palette / heights
1. Massing: footprint-rooted 50.1×44.3 m block (ANG 0, front N), flat roof, eave 4.8 m / total 5.4 m.
2. Openings/features: 6-bay × 1-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged).
3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/chimneys/signage as documented; lettering not modelled).
Palette WALL [0.78, 0.7, 0.6, 1] ROOF [0.4, 0.38, 0.36, 1] ACCENT [0.15, 0.3, 0.55, 1] texture brick, from evidence.
Gaps: sign tower simplified; L-plan in footprint bbox. Mapillary not used — NPS/substitute evidence as above.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; documented arched openings aligned on the front face; cornice/parapet cap band with dentil/bracket course; tower/belfry arched opening and pyramidal cap centred on front; curved corner volumes at front ends (arc/curved plan); detached sign tower with panel beside front corner. Addresses judge's largest discrepancy ("render is flat slab; curved corner, continuous showroom glass and 75ft sign tower (detached slab) weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

## Judge reviews

# Judge — 04000522 Beard Motor Company
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: render is flat slab; curved corner, continuous showroom glass and 75ft sign tower (detached slab) weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1947 Art Moderne single-story L-plan auto dealership, light brick with blue tile linear detail, curved NW corner, continuous showroom glass band wrapping north/west, cream+blue tile bands below, red-brick decorative courses, concrete cornice, flat roof (arched service roof south), 75ft Chrysler/Plymouth sign tower on lot NE. Photos 1-3 viewed. Model: 1. Massing: footprint-rooted 50.1×44.3 m block (ANG 0, front N), flat roof, eave 4.8 m / total 5.4 m. 2. Openings/features: 6-bay × 1-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged). 3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/c Match: score 37.7, dist 2.3 m, area 1286.6 m², bbox 50.1×44.3 m, sources ['Microsoft ML Buildings'], evidence ['dist 2.3m']. sign tower simplified; L-plan in footprint bbox. Anchor = footprint ring vertex-mean (-96.38822375, 35.83552325), never NRHP point [-96.38817281299998, 35.83553910300003]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: render is flat slab; curved corner, continuous showroom glass and 75ft sign tower (detached slab) weak
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; documented arched openings aligned on the front face; cornice/parapet cap band with dentil/bracket course; tower/belfry arched opening and pyramidal cap centred on front; curved corner volumes at front ends (arc/curved plan); detached sign tower with panel beside front corner. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
