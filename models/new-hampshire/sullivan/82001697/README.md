---
nrhp_ref: 82001697
name: Mothers' and Daughters' Club House
state: new-hampshire
county: sullivan
city: Plainfield
address: Main St.
gers_id: a83aed93-987a-4bd6-9e6f-99d296b0a4d8
overture_version: 4
status: finished
lon: -72.35474925
lat: 43.536217275
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001697.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001697.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001697
sculpt: sculpt.py
anchor:
  lon: -72.35474925
  lat: 43.536217275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003e31a138b61652c0830a58bca2c4454075988ae8b21652c0bae1d28ca0c44540ab52c433b21652c08f4248cca2c4454074ebda83b51652c0ed2aa4fca4c445403e31a138b61652c0830a58bca2c44540
  bbox:
  - -72.3548719
  - 43.5361496
  - -72.3546266
  - 43.536285
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 1e897fb9-cf34-4ff7-bda3-e7da043dc180
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001697 — Mothers' and Daughters' Club House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

One-story 5x1 bay white clapboard 45x26ft, pyramidal hipped roof, large windows N+S, fireplace east end, small kitchen/utility + 15x15ft woodshed attached east, trellised front (west) porch added early. Photo 1 viewed (front+south): white walls, 5 tall south sash, west trellis porch, brick chimney near east/ridge.

## Match decision

Chosen GERS `a83aed93-987a-4bd6-9e6f-99d296b0a4d8` v4, score 90.0, dist 0.0 m,
area 149.1 m², sources Microsoft ML Buildings. confident: point-in-footprint, score 90.0, 149.1m2; 18.0x8.5m outline matches 45x26ft main + 15x15ft east woodshed. Rejected 17.8m shed fragment and 18.5m/330.7m2 neighbour.
Anchor = footprint ring vertex-mean (-72.35474925, 43.536217275), never the NRHP point
(-72.35475657999996, 43.536184657000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.0×8.5 m frame (u at 156.0°),
   blocks/roofs per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tablets/plaques as
   documented; lettering not modelled.

Heights eave 3.6 m / total 6.4 m. Eave 3.6m/total 6.4m from one-story 45x26ft form + Photo 1 hip proportion.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 82001697 Mothers' and Daughters' Club House
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Trellis porch roof overhangs the footprint at the entry; pull it inside the outline or document the projection.
footprintProblem: none

One-storey 45x26 ft white block, pyramidal hip roof, five tall south windows, east kitchen/woodshed and trellised west porch match nomination/photo.
Porch columns/rail and brick chimney near east ridge present; window rhythm regular.
Large N+S windows could be taller; fireplace/utility detail minimal.
Point-in-footprint outline matches main+woodshed dimensions; confident.
