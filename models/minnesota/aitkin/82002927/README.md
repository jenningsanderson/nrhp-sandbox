---
nrhp_ref: '82002927'
name: Potter/Casey Company Building
state: minnesota
county: aitkin
city: Aitkin
address: E. Minnesota Ave. between 1st and 2nd Sts., NW
gers_id: ec58ec2c-95ab-4335-a415-e295470e27b0
overture_version: 1
status: finished
held_reason: null
lon: -93.70630503
lat: 46.53283718
eave_height_m: 8.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002927.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002927.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002927
sculpt: sculpt.py
anchor:
  lon: -93.70630503
  lat: 46.53283718
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000052109777306d57c00d8d278238444740d204e511376d57c03c11c479384447401fe7470d376d57c010edbebe31444740799109f8356d57c03a6c6cc031444740b63f619a336d57c0e16822c731444740a0f2f972306d57c0c92654cb3144474052109777306d57c00d8d278238444740
  bbox:
  - -93.7064862
  - 46.5327681
  - -93.7060821
  - 46.5329745
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 82002927 — Potter/Casey Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1902 Potter/Casey (Washington Block): 2-storey light brick/metal trim, flat roof/parapet, street (west) facade 2nd-level rectangular double-hung windows flanked by polygonal bay windows at either end, arched openings N/S, metal cornice/block modillions, triangular parapet projections at facade ends, metal belt course, engaged brick pilasters separating three storerooms (storefront infill altered). Photo viewed (AUTO PARTS storefronts).

## Match decision

chosen candidate idx0 score 39.8 dist 0.2m area 704.3m2 margin_vs_other 8.5 sources OpenStreetMap name=None; footprint 30.9x22.8m at 0deg. Anchor = footprint ring vertex-mean (-93.70630503, 46.53283718), never the NRHP point [-93.70648859399995, 46.532829614000036].
Identity: awaiting judge; score 39.8 dist 0.2m, margin 8.5 over credit-union neighbour.

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.9×22.8 m on footprint axes (u at 0°, centre offset 1.6,3.77), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/sign boards as documented; lettering not modelled.

Heights eave 8.2 m / total 9.4 m from nomination form and photo proportion.
Palette wall [0.72, 0.6, 0.46, 1] roof [0.35, 0.34, 0.33, 1] accent [0.45, 0.48, 0.45, 1] texture brick.
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or text where Photos PDF placeholder) were used; see Evidence.

## Judge reviews

# Judge - 82002927 (mn17j, independent judge, not sculptor)

Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: upper west facade has only four rectangular windows between the bays where the photo shows about seven, and storefronts are plain glazed slabs
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Two-storey light-brick flat-roof block, polygonal bay windows at both ends of the west facade with triangular parapet projections, three storefronts separated by engaged pilasters, metal belt course/cornice bands and arched N/S openings match nomination and photo. Footprint rectangle 30.9x22.8m almost exactly equals the 704.3m2 polygon (score 39.8, dist 0.2m, margin 8.5 over the credit-union neighbour - accepted). Signage/lettering not modelled; storefront infill alteration not distinguished.

## Regression / detail check
Stage-1/2/3 glTFs all present and distinct; candidate.gltf is byte-identical to stage-3. No stage-3 complexity without evidence was found beyond the items named above; window regularity/bay rhythm, chimneys, dormers, signage and silhouette details were checked against Section 7/photos (statue-vs-spire type errors: none; spire/dome simplifications noted where present). Rendered with pipeline/render_gltf_png.py - note that renderer ignores wall textures (tan walls in render are an artifact; materials scored from sculpt.py WALL/TEXTURE) and its painter sorting can bury overlapping geometry, so openings were also verified from sculpt.py coordinates.

Evidence: nomination Text + Photos from cache-mn17 (placeholder Photos PDFs for 100002502/100002503 labelled text-only). No sculpt.py edits made by judge.
