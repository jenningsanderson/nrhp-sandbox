---
nrhp_ref: 03001386
name: Liston Range Front Lighthouse
state: delaware
county: new_castle
city: Bay View Beach
address: 1600 Belts Rd.
gers_id: a4870325-8a51-40c5-bda0-e15d4e568729
overture_version: 2
status: finished
lon: -75.591847325
lat: 39.48274035
eave_height_m: 6.4
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001386.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001386.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001386
anchor:
  lon: -75.591847325
  lat: 39.48274035
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001c3d23b6e0e552c08b95873bcdbd434062878ca2e2e552c0395be5aecabd4340ce9fdbf0e0e552c01d2098a3c7bd434052b5dd04dfe552c06f5a3a30cabd43401c3d23b6e0e552c08b95873bcdbd4340
  bbox:
  - -75.5919577
  - 39.482655
  - -75.591737
  - 39.4828257
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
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

# 03001386 — Liston Range Front Lighthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Sec.7: 36x33ft 2-storey weatherboard dwelling, hip roof, oversized dormer storey with triple windows, light tower + pyramidal cap + widow's walk, full-width Tuscan porches E/W, chimneys flanking. Aerial + land-side photos viewed; outbuildings not modelled.

Identity confidence: high (exact name, Bayview Beach shore location, size = house+porches). Chosen GERS a4870325-8a51-40c5-bda0-e15d4e568729 v2,
score None, dist None m, area 179.5 m2,
Overture height 4.284802436828613, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Liston Range Front Light",
evidence ["exact Overture name 'Liston Range Front Light' at Bayview Beach; NRHP point displaced to Wilmington"]. NRHP point [-75.56097343199997, 39.76224661100008] (never the anchor).
Match decision: REASSIGNED: matches top candidate (Wilmington, beside Academy of Medicine) rejected — NRHP point displaced ~31 km from Bay View Beach. Chosen exact-name 'Liston Range Front Light' a4870325-8a51-40c5-bda0-e15d4e568729 v2 at 39.48274,-75.59185, area ~179.5 m2 (13.6x13.2 m = house + porches), Overture height 4.28 m (below eave, unused). Score/dist vs displaced NRHP point not meaningful.
Anchor = footprint ring vertex-mean (-75.591847325, 39.48274035), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   cornices/parapets/chimneys/porches as documented; lettering not modelled.

Heights: eave 6.4 m, total 15.0 m. 2-storey dwelling eave 6.4 m, hip ridge 9.0 m, oversized dormer/tower storey to 11.2 m, widow's walk, light tower + pyramidal cap 15.0 m (Sec.7 storeys + Photos); Overture height 4.28 m is below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge — 03001386 (New Castle tranche NJ1, independent judge, did not sculpt)

Final scores: 4/3.5/4/3.5/4 = 3.8
Verdict: PASS
Largest discrepancy: Brick chimneys flanking the tower are pale wall-material and largely buried in the hip roof; side projecting window is a blank trim box.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, no category <3, footprint >=3). Judged against cached nomination Text/Photos (cache-NC1) and candidate.gltf render in judge-scratch-NJ1/03001386.png. Note: flat renderer shows textured walls as tan and painter-sort artifacts on large roof triangles; materials judged from sculpt.py palette/texture, geometry from render + code.

Justification: Massing: square 2-storey dwelling, hip roof, oversized dormer/tower storey, smaller light tower with pyramidal cap and full-width E/W porches match Sec.7 and aerial/land-side photos. Openings: central doors, regular flanking sash, triple dormer windows E/W and tower lights; dormer N/S sides blank and bracketed side projection lacks glazing. Features: Tuscan porch columns/rails, pedimented porch entries, widow's-walk platform and balustrade all present. Materials: white weatherboard and dark standing-seam roof correct; chimneys should be brick, not pale. Footprint: 13.6x13.2 m rectangle fits 36x33 ft house plus porches at the Bay View Beach shore site; outbuildings correctly omitted.

Identity confidence: high — exact-name 'Liston Range Front Light' footprint at Bayview Beach; NRHP locator point is displaced ~31 km to Wilmington and was rightly rejected.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
