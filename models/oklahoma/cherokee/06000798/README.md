---
nrhp_ref: 06000798
name: American Legion Hut
state: oklahoma
county: cherokee
city: Oklahoma
address: Tehlequah City Park, jct. of E Shawnee St. and N. Brookside Ave.
gers_id: 8a950e00-5396-4b00-8fe7-b99aa5a0ea9d
overture_version: 2
status: finished
held_reason: null
lon: -94.96790005
lat: 35.91345562
eave_height_m: 4.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000798.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000798.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000798
sculpt: sculpt.py
anchor:
  lon: -94.96790005
  lat: 35.91345562
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000090ba42c4f2bd57c0289595cbebf441405abbed42f3bd57c023de95b8e9f44140f65a75c2f0bd57c0d1e57228e8f441404abb2c81efbd57c087c5a86bedf44140ae1ba501f2bd57c0d9bdcbfbeef441403128d368f2bd57c06f55c84bedf44140c55ad7c3f2bd57c0f838d384edf4414024ed461ff3bd57c0b178a004ecf4414090ba42c4f2bd57c0289595cbebf44140
  bbox:
  - -94.9679725
  - 35.9133349
  - -94.9677432
  - 35.9135432
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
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

# 06000798 — American Legion Hut

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence

1937 WPA American Legion Hut, rectangular native stone, side-gabled asphalt roof exposed rafters, stone entry porch front-gabled soldier-arch keystone, 1/1 + 4/1 ribbon windows stone sills/headers, stepped stone chimney north, rear cinder-block addition. Photos p1 front/p3 rear viewed.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `8a950e00-5396-4b00-8fe7-b99aa5a0ea9d` v2, score 34.8, dist 5.2 m,
area 292.2 m², sources OpenStreetMap, Microsoft ML Buildings, name None.
score34.8 dist5.2m area292 margin27.5; includes rear addition.
Anchor = footprint ring vertex-mean (-94.96790005, 35.91345562), never the NRHP point
(-94.96778478499994, 35.913297800000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.98×19.26 m block on footprint axes
   (u at 85.6°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; ribbon/clerestory glazing band across front; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

Heights eave 4.6 m / total 6.8 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
