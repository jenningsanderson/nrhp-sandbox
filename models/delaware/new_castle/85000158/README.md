---
nrhp_ref: '85000158'
name: Wilmington Savings Fund Society
state: delaware
county: new_castle
city: Wilmington
address: 838 N. Market St.
gers_id: 9fae5002-87d7-40c1-b00b-800c9a760dc2
overture_version: 1
status: finished
lon: -75.5480962
lat: 39.7443246
eave_height_m: 12.4
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000158.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000158.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000158
anchor:
  lon: -75.5480962
  lat: 39.7443246
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000082a21e4718e352c061e52bdc4ddf434040d8ce9c1ae352c0359314fd46df4340daaa24b20fe352c0feb220393edf43403bea43720de352c0dd0bcc0a45df434082a21e4718e352c061e52bdc4ddf4340
  bbox:
  - -75.5484993
  - 39.7440864
  - -75.5476957
  - 39.7445636
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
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

# 85000158 — Wilmington Savings Fund Society

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf`. Rounds stage-1 massing, stage-2 openings, stage-3 materials/refinement (= candidate), pending independent judge; status held.

## Evidence
1920 Neo-Classical bank, 3-story rectangular, limestone-faced masonry, granite water table; portico Egyptian Revival columns N/E/W facades, solid smooth ashlar corners, large recessed metal windows behind columns; Market entrance limestone surround ornate denticulated pediment lintel, twin steel/glass doors; denticulated cornice, engraved sign band + rosettes over columns, flat roof balustrade. 1963 3-story office wing south end, large aluminium central window, flat roof parapet ornate cornice, compatible materials. Photo p1: Market front 4 columns/3 tall windows, long 9th St colonnade ~9 bays, balustrade.

## Match decision
Top candidate exact name score115 point-in 1686.5m2; 26.3x64.4m = 86.6x210.5ft boundary exactly. Identity confident. Temple/wing split within single footprint inferred (wing south ~1/3).
Chosen GERS 9fae5002-87d7-40c1-b00b-800c9a760dc2; area(s) [1686.5] m2, Overture height(s) [None]. Anchor = footprint ring vertex-mean (-75.5480962, 39.7443246), unverified. No Mapillary used.

## Model / stages / heights
1. Massing rooted in footprint (u depth ESE at -28°, v along front). 2. Openings/features per Section 7/photos. 3. Materials/trim/cornice refinement.
Heights eave 12.4 m, total 13.4 m from storeys/photo proportions (Overture height noted above where present).
Uncertainties: unseen/rear elevations follow documented rhythm; inferred internal splits (penthouse/wing/annex) labelled in sculpt.py; lettering/signage not modelled; curved storefronts/canopies approximated straight.

## Judge reviews

# Judge — 85000158 Wilmington Savings Fund Society (separate critical judge NJ26)

Final scores: 4.0/3.5/4.0/4.0/4.5 = 4.0
Verdict: PASS
Largest discrepancy: 1963 south office wing is under-modelled — one oversized Market window/door and seven full-height south windows instead of three office floors.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: confident — exact-name top candidate, 26.3 x 64.4 m footprint matches the 86.6 x 210.5 ft boundary exactly; photo confirms Market temple front and long Ninth Street colonnade. Temple block plus lower south wing, four Market columns with three tall recessed windows, ten-column Ninth Street colonnade, King Street columns, entablature/sign band, entrance pediment block, granite water table and roof balustrade (two sides) give a recognisable Neo-Classical bank. Deductions: round columns rather than Egyptian Revival forms, solid ashlar corners not distinguished, balustrade incomplete, rosettes/engraved lettering absent, wing fenestration oversimplified. Materials palette is the strongest of this batch: pale limestone stone-textured wall, cream trim/entablature, dark accent glazing/granite. Footprint rectangles ~1,674 m2 vs 1,686.5 m2.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
