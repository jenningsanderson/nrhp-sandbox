---
nrhp_ref: '93000635'
name: Collison House
state: delaware
county: new_castle
city: Newport
address: 21 N. Walnut St., Christiana Hundred
gers_id: 293c812d-0074-40f2-9946-459036d9e053
overture_version: 2
status: finished
lon: -75.60743384444444
lat: 39.7147214
eave_height_m: 6.6
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000635.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000635.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000635
anchor:
  lon: -75.60743384444444
  lat: 39.7147214
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003ae63c63dfe652c0d16a92697edb434098fcaab7e1e652c0ef552b137edb43404bbe2374e1e652c05641b1ba7adb43401c261aa4e0e652c08cf84ecc7adb4340bdaab35ae0e652c07a5f4b7e7adb43408797f100e0e652c01b57128f7adb4340281c8bb7dfe652c03e89192b7bdb4340a6ca411adfe652c044bc1a457bdb43403ae63c63dfe652c0d16a92697edb4340
  bbox:
  - -75.6075267
  - 39.7146757
  - -75.6073671
  - 39.7147953
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000635 — Collison House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Sec.7: ca.1885 Second Empire/Eastlake, 2.5-story mansard-roofed frame dwelling facing east, essentially square, three bays wide by three deep, German siding, parged brick foundation, bracketed cornice, steep asphalt mansard with gabled Eastlake dormers. East facade symmetrical: transomed central entrance, small pedimented portico on chamfered posts, narrow 2/2 windows, louvered shutters ground floor, three 2/2 second-story windows. North: outer-bay windows+dormers, irregular central bay (shifted window, secondary entrance with hood, blank second story), brick interior chimney above mansard. South: two-story three-sided projecting bay (eastern section, narrow 1/1) + paired 2/2 west, two broad gabled dormers. West rear: three irregular bays, one-story hip-roofed enclosed porch across center+south bays. Photos pp.1 (east facade),3 (from southwest) viewed; pp.2,4 captions.

Identity confidence: confident — exact Overture name 'Collison House', score 60.2, dist 4.8 m; square 3x3-bay plan + south bay bump in footprint match Sec.7/photos. Chosen GERS 293c812d-0074-40f2-9946-459036d9e053 v2,
score 60.2, dist 4.8 m, area 144.0 m2,
Overture height 6.67156457901001, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Collison House",
evidence ['dist 4.8m', "name-sim 1.00 'Collison House'"]. NRHP point [-75.60746527199996, 39.71463606300006] (never the anchor).
Match decision: Top candidate kept (score>=34): exact name, 4.8 m, 144.0 m2. Footprint main block u-7.1..5.3/v-3.8..7.7 (ANG 5 deg, u east) with south bay protrusion u-2.7..2.3 to v-5.0; bay reads centred-east in footprint vs 'eastern section' in text — modelled where footprint puts it, flagged. West enclosed porch restored just outside footprint west edge per Sec.7/Photo p.3.
Anchor = footprint ring vertex-mean (-75.60743384444444, 39.7147214), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 6.6 m, total 10.3 m. Cornice/eave 6.6 m (two stories; Overture height 6.67 m agrees), mansard top 10.0 m, brick chimney 10.3 m, from Sec.7 storey count + Photos pp.1,3 proportions.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge NJ33 (independent, did not sculpt) — 93000635 Collison House
Final scores: 4.0/3.5/3.5/4.0/3.5 = 3.7
Verdict: PASS
Largest discrepancy: South three-sided bay sits centred in the footprint rather than in the eastern section Sec.7/photos show, and its side faces lack second-story windows.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Square 2.5-story block, two-tier steep mansard, south bay, west hip-roofed enclosed porch and east pedimented portico read correctly against Photos pp.1,3. East 3-bay symmetry, north irregular centre with blank second story, south paired west windows and dormers on all slopes (west inferred) are regular and documented; north door hood, bay upper side windows and Eastlake dormer stickwork are missing, and the brick chimney is roof-coloured. Materials scored from sculpt.py, not the beige render: off-white clapboard approximating German siding, near-black asphalt mansard and black ground-floor shutters match. Footprint is the exact-named building with the bay bump in-plan; west porch restored just outside the footprint per Sec.7.
Identity confidence: confident — exact Overture name, 4.8 m, square 3x3-bay plan plus south bay match Sec.7/photos.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
