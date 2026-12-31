---
nrhp_ref: 83004083
name: Strongman, William, House
state: new-hampshire
county: cheshire
city: Dublin
address: Old County Rd.
gers_id: fc488146-fb86-4331-b3a8-6e0fb9256ad2
overture_version: 4
status: finished
held_reason: null
lon: -72.0387177
lat: 42.90549
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004083.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004083.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004083
sculpt: sculpt.py
anchor:
  lon: -72.0387177
  lat: 42.90549
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000055c84bed7b0252c0cc1a063de57345408b68e0ec7b0252c06ed685c4e27345409eb12fd9780252c003965cc5e2734540337106da780252c0784485eae673454039454772790252c0e384aee9e673454003a5b272790252c0416d0a1ae9734540df104f1b7a0252c0416d0a1ae9734540aa70ba1b7a0252c0a6fe30f8ea73454002cd8c237b0252c0a6fe30f8ea734540386d21237b0252c0d12d2a98e77345407a8d5da27a0252c0d12d2a98e7734540af2df2a17a0252c0cc1a063de573454055c84bed7b0252c0cc1a063de5734540
  bbox:
  - -72.0388139
  - 42.9053579
  - -72.038626
  - 42.9056082
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004083 — Strongman, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (nomination Text read; Photos PDF viewed)

William Strongman/Wyman House: 2-1/2-story white clapboard house facing Old County Rd, main section 1899 Colonial Revival reminiscent of 17th-century late-medieval house, tall proportions, paired multi-pane windows; 1-1/2-story late-18th-century ell to rear (north) with steeper roofline and extended shed dormers; large 2-story suspension barn/carpenter shop north not modelled. Photos: front facing north view of tall main block, side view facing east showing main right + ell centre + barn left.

## Match decision

ASSUMPTIVE identity_held: nearest fc488146 262.9m2 dist26.8m score13.2, next 229m rejected; outline stepped south main block + narrower north ell converges exactly with main+rear ell plan. Just over 25m, isolation + form convergence.
Chosen GERS `fc488146-fb86-4331-b3a8-6e0fb9256ad2` v4, score 13.2, dist 26.8 m,
area 262.9 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.0387177, 42.9054900), never the NRHP point
(-72.03829276999994, 42.90548353100007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 0°,
   front at -v), roof forms per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: chimneys, porch/pergola/balcony, bands, dormers, steps as
   documented; unseen elevations follow the documented rhythm.

Heights eave 6.4 m / total 9.4 m from nomination storeys and
photo proportion. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Judge HELD largest discrepancy addressed: Ell shed dormers glazed (paired lights) with sloped shed caps on both slopes; solid west pergola slab replaced with open rafter pergola; invented 5-bay front replaced with paired multi-pane window groups flanking the door on both floors. Regression/detail check: window regularity and silhouette re-checked against nomination description; no invented dormers/ornament added. Saved as `rounds/stage-5.gltf`; awaiting independent re-judge (JUDGE.md untouched).

## Judge reviews

# Judge review — 83004083 Strongman, William, House
Judge agent: 142285f1-c20b-4da0-971b-9b9e618877e2 (separate judge)
Final scores: 4/3/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Glaze and shape the ell shed dormers and replace the solid west pergola slab with an open pergola; paired-window rhythm needs tightening.
footprintProblem: unsure-match
Tall 2.5-story main block with narrower rear ell and steep roofs matches the stepped footprint and side photo.
Front windows are a regular invented five-bay rhythm rather than the paired multi-pane grouping described/photographed.
Shed dormers are blank boxes on both ell slopes and pergola is a solid slab, weakening silhouette detail.
Identity assumptive at 26.8 m but stepped main-plus-ell outline convergence is exact; white clapboard/dark roof correct.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Ell dormers remain four boxy units rather than extended shed dormers running along the slopes; lengthen/merge them if iterating further.
footprintProblem: unsure-match
Paired multi-pane window groups replace the invented five-bay front, ell dormers are glazed with shed caps, and the west pergola (visible in photo) is now an open rafter frame. No window-regularity regression; pairs are regular and evidence-based. Improvement vs prior mean 3.4; identity assumptive but stepped main-plus-ell outline convergence is exact.
