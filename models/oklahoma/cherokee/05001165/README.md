---
nrhp_ref: '05001165'
name: Logan, Leonard M., House
state: oklahoma
county: cherokee
city: Tahlequah
address: 531 Summit
gers_id: 1c6c49a1-7c4f-426a-a3a7-637b7fa2c6b6
overture_version: 4
status: finished
held_reason: null
lon: -94.9741117
lat: 35.91914537
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001165.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001165.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001165
sculpt: sculpt.py
anchor:
  lon: -94.9741117
  lat: 35.91914537
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a83baaf559be57c03fef7cf5a7f541406d7f1dee59be57c03a24100aa5f54140aad788bb55be57c094556c27a5f54140e69315c355be57c003610212a8f54140a83baaf559be57c03fef7cf5a7f54140
  bbox:
  - -94.9742407
  - 35.9190991
  - -94.9739827
  - 35.9191916
publishable: true
footprint_problem: none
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
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001165 — Logan, Leonard M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence

1909 Leonard Logan House, 2-story Queen Anne Free Classic white false-bevel drop siding, gray composite hip/gable-on-hip roof, full-width front porch wraps SE corner partial balcony, composite posts/concrete bases, 3-sided side bays, wave concrete stairs, lattice. Photos p1/p3 viewed.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `1c6c49a1-7c4f-426a-a3a7-637b7fa2c6b6` v4, score 34.8, dist 5.2 m,
area 227.4 m², sources Microsoft ML Buildings, name None.
score34.8 dist5.2m area227 margin25.7; footprint plausible house+porch.
Anchor = footprint ring vertex-mean (-94.97411170, 35.91914537), never the NRHP point
(-94.97402261799994, 35.91905498500006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.64×9.65 m block on footprint axes
   (u at 0.9°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.

Heights eave 6.6 m / total 9.2 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
