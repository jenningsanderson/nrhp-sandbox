---
nrhp_ref: '94000488'
name: Tahlequah Armory
state: oklahoma
county: cherokee
city: Tahlequah
address: 100 Water Ave.
gers_id: 76e62496-0292-456c-9614-561ccb5a3498
overture_version: 2
status: finished
held_reason: null
lon: -94.96920237
lat: 35.91310519
eave_height_m: 6.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000488.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000488.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000488
sculpt: sculpt.py
anchor:
  lon: -94.96920237
  lat: 35.91310519
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000002d2dd96704be57c006802a6edcf4414070534d5a02be57c07f9763c3e4f4414037e0f3c308be57c0f4458ce8e8f441407ebacb8f09be57c0b4626eade5f44140017f42870abe57c0c89750c1e1f44140ae3e688709be57c03f2a0f1ce1f441409b711aa20abe57c07d2656a1dcf441400fb2d1de05be57c0fcafce8cd9f44140e019c80e05be57c0060a61dadcf441402d2dd96704be57c006802a6edcf44140
  bbox:
  - -94.969399
  - 35.9128891
  - -94.9688936
  - 35.9133578
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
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

# 94000488 — Tahlequah Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence

Tahlequah Armory, rectangular 1-story 126x142ft uncoursed squared polychromatic sandstone, fortress castellated facade, cut-stone parapet, projecting stepped flat-topped entrance portal, steel hopper windows concrete sills, pediment pilasters arrow slits, barrel-roof drill hall section. Photos p1/p3 viewed.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `76e62496-0292-456c-9614-561ccb5a3498` v2, score 90.0, dist 0.0 m,
area 1462.9 m², sources OpenStreetMap, Microsoft ML Buildings, name Armory Municipal Center.
score90 point-in area1463 named Armory Municipal Center; close to 1660m2 nomination.
Anchor = footprint ring vertex-mean (-94.96920237, 35.91310519), never the NRHP point
(-94.96910952499996, 35.91309581400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 51.51×48.97 m block on footprint axes
   (u at 39.9°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.

Heights eave 6.2 m / total 7.4 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
