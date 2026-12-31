---
nrhp_ref: '83001382'
name: Williams, James, House
state: delaware
county: kent
city: Kenton
address: DE 42
gers_id: bac331a9-f4f1-4a57-9a29-b101608bc880
overture_version: 2
status: finished
lon: -75.64668906
lat: 39.22000600666667
eave_height_m: 6.4
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001382.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001382.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001382
anchor:
  lon: -75.64668906
  lat: 39.22000600666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000673e8cb564e952c03db25eb12b9c4340791cab3965e952c07abcda9b299c43407434fdc863e952c0d9b0a6b2289c4340ea92718c64e952c0706880c1249c4340e506e86363e952c059405711249c4340099b4bbb62e952c00ac5b189279c43403362b02c62e952c0512ff834279c4340b08394e961e952c021edda39289c4340daba8a7b62e952c0033054b4289c4340bce9961d62e952c056fa64202a9c4340daba8a7b62e952c0f64d50792a9c4340151bf33a62e952c037f5262b2b9c43407434fdc863e952c0e93d3a1a2c9c43405016630564e952c0baa5304a2b9c4340673e8cb564e952c03db25eb12b9c4340
  bbox:
  - -75.6468033
  - 39.2198507
  - -75.6466011
  - 39.2200959
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001382 — Williams, James, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text K-1372: brick 2-story 5-bay center-hall, built 1848, Greek Revival details, seven-course common bond, 6/6 windows, original shutters, panelled double door with 3-light transom, 1880s 3-bay porch chamfered posts/sawn brackets, pair of dormers with round-arch windows/classical pilasters, box cornice partial returns, interior gable-end chimneys with pots, rear wing same date corbelled cornice, 1880s projecting bays east gable/rear, exterior bathroom attached second floor east gable/rear wing on chamfered posts/trellis, concave pyramidal roof. Photos: 5-bay facade, dormers, porch; rear view wing, white bathroom tower, bay window.

MATCH: REASSIGNED: top candidate f8312d14 (score 64.5, dist 5.5 m, 164.4 m2, height 15.0 m) is a farm outbuilding/granary complex SE in the nominated polygon, rejected by form/height/name; second candidate bac331a9 named 'James Williams House' (score 47.5, dist 59.5 m, 241.9 m2, polygon-overlap 1.00) chosen. Barn candidate de64e150 also in polygon, not modelled. Identity high (exact name+5-bay form).
Chosen: bac331a9-f4f1-4a57-9a29-b101608bc880 v2, score 47.5, dist 59.5 m, area 241.9 m2, Overture height 4.012935638427734, name James Williams House, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['polygon-overlap 1.00 of footprint', "name-sim 0.70 'James Williams House'"]. NRHP point [-75.64657010110024, 39.21932113835762] (never the anchor).
Anchor = primary footprint ring vertex-mean (-75.64668906, 39.22000600666667), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (brick), trim bands, cornices/chimneys/porches/dormers as documented.

Heights: eave 6.4 m, total 9.7 m. Eave 6.4/ridge 9.7 m, chimney pots to 10.6 m, from 2-story+dormer photos; Overture height 4.01 m is below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are labelled in the sculpt.py docstring. Footprint problem: complex named outline includes main+rear wing+bays; splits inferred; bathroom tower position from rear photo.

## Stage 5 fix (HELD judge KJ14, largest discrepancy)
Exterior bathroom tower now white frame (`trim`) with dark shutters and roof finial, standing clear of a lowered shallow rear-wing roof (ridge 7.7→6.7 m, east photo); east projecting bay rebuilt as a white-framed bay with cap roof and east/south windows instead of a brick slab; original white shutters added flanking every 5-bay facade sash (both floors) with sash/door accent darkened so they read; small attic pair added on east gable. Bay/window regularity and main silhouette unchanged. Render-checked vs nomination photos (isometric renderer ignores brick texture); candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge KJ14 — 83001382

Final scores: 3.5/3.5/3.0/3.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: White exterior bathroom tower is modelled in brick wall material and tucked under the rear-wing roof; east projecting bay reads as a detached slab and no white shutters are modelled.
footprintProblem: merged

Identity: high — reassignment to named 'James Williams House' footprint is correct; top-scoring farm outbuilding/granary and barn in the nominated polygon were rightly rejected. Massing/roof 3.5: 2-story 5-bay brick main block, same-date rear wing, bathroom tower and gable roofs present, rear-wing roof steeper/larger than the low rear roof in the east photo. Openings/bays 3.5: 5-bay facade, centre double door, dormers and rear-wing windows correct; side/rear bays sparse and shutterless. Features 3.0: 3-bay bracketed porch, dormers, chimneys/pots, trellis posts and pyramidal bathroom roof present, but bathroom should be white frame, dormers lack round-arch/pilaster detail, projecting bay is a plain slab. Materials/color 3.5: brick texture/color and pale trim correct in code (render ignores texture), white shutters/bathroom missing. Footprint fit 3.5: complex merged outline includes main, rear wing and bays; splits inferred. Independent judge KJ14, did not sculpt; rendered candidate.gltf and compared with cache-K9 nomination text/photos.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Rear-wing east elevation is largely blank against the east photo's windows, and dormers still lack round-arch/pilaster detail with the bathroom trellis reduced to posts.
footprintProblem: merged
Justification: Candidate verified identical to rounds/stage-5.gltf (sha256 match) and rendered against cache-K9 nomination photos/text. Stage-5 fix addressed the prior largest discrepancy: exterior bathroom tower is now white frame with dark shutters, pyramidal roof and finial, standing clear of the lowered shallow rear-wing roof; east projecting bay is white-framed with cap roof and east/south windows rather than a brick slab; white shutters flank every regular 5-bay facade sash on both floors, and the east-gable attic pair is present. Massing/roof 3.5: 2-story 5-bay main block, rear wing and bathroom tower read correctly, though rear-wing volume remains broad. Openings/bays 3.5: facade rhythm regular, no regression or unevidenced complexity; side/rear openings sparse. Features 3.5: bracketed 3-bay porch, dormers, chimneys/pots, bay and bathroom present, detail simplified. Materials/color 3.5: brick (texture in code, ignored by renderer), white bathroom/shutters and dark sash now match photos. Footprint fit 3.5: merged complex outline (main+rear wing+bays) with inferred splits. Identity confidence: high — named 'James Williams House' footprint, farm/barn candidates rightly rejected.
