---
nrhp_ref: '85000150'
name: Govatos'/McVey Building
state: delaware
county: new_castle
city: Wilmington
address: 800 N. Market St.
gers_id: bdafb092-61d1-42f8-a0f2-fb06e9632207
overture_version: 1
status: finished
lon: -75.5489326
lat: 39.74338926
eave_height_m: 11.2
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000150.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000150.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000150
anchor:
  lon: -75.5489326
  lat: 39.74338926
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000478dae7724e352c05b898a822adf434017c15a1025e352c08ce54cc928df4340a9f57ea31de352c00ca947bf22df4340563fdb0f1de352c01d0e017624df4340475f9c5324e352c06d9857642adf4340478dae7724e352c05b898a822adf4340
  bbox:
  - -75.5491372
  - 39.7432479
  - -75.5486488
  - 39.7434848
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
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000150 — Govatos'/McVey Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf`. Rounds stage-1 massing, stage-2 openings, stage-3 materials/refinement (= candidate), pending independent judge; status held.

## Evidence
1895, 3-story Queen Anne commercial, rectangular bearing-wall brick, tan brick upper floors; Market 1st: 3 small display cases, black granite foundation, 2 recessed doorways, canopy, ashlar stucco arch + Govatos sign; pressed-copper half-octagonal bay floors 2-3, 30/1 double-hung, pediment on brackets; flat roof, pressed-metal denticulated cornice + parapet. E 8th facade: storefront wraps ~20ft, 1/3/5 E8th bricked/stuccoed, 7 E8th display+recessed door; upper half-octagonal bays separated by paired 30/1 windows, rusticated lintel, corbelled dentils. Photo p1 corner view confirms corner bay + long 8th St row of bays/pediments.

## Match decision
REASSIGNED from top 5136f58e (score90 point-in, 536m2, ~12m wide = merged with neighbour) to named bdafb092 score64.8 dist0.2m 290.3m2: exact name, 6.6m Market front vs 20ft parcel frontage, 43.8m depth along 8th. Identity confident.
Chosen GERS bdafb092-61d1-42f8-a0f2-fb06e9632207; area(s) [290.3] m2, Overture height(s) [None]. Anchor = footprint ring vertex-mean (-75.5489326, 39.74338926), unverified. No Mapillary used.

## Model / stages / heights
1. Massing rooted in footprint (u depth ESE at -28°, v along front). 2. Openings/features per Section 7/photos. 3. Materials/trim/cornice refinement.
Heights eave 11.2 m, total 12.0 m from storeys/photo proportions (Overture height noted above where present).
Uncertainties: unseen/rear elevations follow documented rhythm; inferred internal splits (penthouse/wing/annex) labelled in sculpt.py; lettering/signage not modelled; curved storefronts/canopies approximated straight.

## Judge reviews

# Judge — 85000150 Govatos'/McVey Building (separate critical judge NJ26)

Final scores: 4.0/3.5/3.0/3.5/4.5 = 3.7
Verdict: PASS
Largest discrepancy: Identity half-octagonal copper bays lack their triangular pediments on brackets — Market bay is a flat-capped box and Eighth Street bays have flat trim caps.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: confident — reassigned from a merged neighbour to the named footprint; 6.6 m Market front and 43.8 m Eighth Street depth match the 20 ft x 137.3 ft parcel, and the corner photo confirms corner bay plus long row of bays. Long narrow 3-storey flat-roof massing, three Market display cases with two recessed doors, wrapped corner storefront, paired upper windows between four Eighth Street bays, cornice/sign bands and canopy are all present and regular. Deductions: no pediment/bracket silhouette (photo's strongest feature), bricked/stuccoed Eighth Street storefronts are rendered as dark glass panels instead of wall-coloured infill, awnings on Eighth Street are missing, and lettering is absent. Materials palette: tan-brick wall, cream trim, dark green-brown accent for pressed copper/black granite/canopy is plausible and consistent; accent doing triple duty for copper, granite and glazing is acceptable at this scale. Footprint rectangles ~294 m2 vs 290.3 m2 footprint.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
