---
nrhp_ref: 85002777
name: Hoyt Shoe Factory
state: new-hampshire
county: hillsborough
city: Manchester
address: 477 Silver and 170 Lincoln Sts.
gers_id: b0accf56-0fb9-405f-bd93-e2cabf2c26d6
overture_version: 2
status: finished
held_reason: null
lon: -71.451217
lat: 42.977632375
eave_height_m: 14.0
total_height_m: 21.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002777.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002777.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002777
sculpt: sculpt.py
anchor:
  lon: -71.451217
  lat: 42.977632375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d000000a4bb35fae2dc51c08363e0ca237d45402457fb85e8dc51c06b2112cf237d4540b916d286e8dc51c0dd2ae33a217d45401719d302eadc51c072eab93b217d454041988004eadc51c0682096cd1c7d4540a14acd1ee8dc51c03fa1e8cb1c7d45400c8bf61de8dc51c0a84b6b781f7d454068ba8dbce2dc51c0c08d39741f7d4540fd7964bde2dc51c0df0841fd1d7d45400abb287ae0dc51c020cabcfa1d7d4540405bbd79e0dc51c03d0b42791f7d4540caa65ce1dddc51c0148c94771f7d4540caa65ce1dddc51c0433e43931f7d4540f517d57ddbdc51c085ffbe901f7d4540bf77407edbdc51c0082692431f7d45402f8672a2dddc51c031a53f451f7d4540c44549a3dddc51c05182a3891c7d454019220269dadc51c092431f871c7d454084622b68dadc51c0a2a2a0ca1f7d4540139040cddadc51c0a2a2a0ca1f7d4540d8d3b3c5dadc51c05ace4aff377d4540296a7a9adddc51c0844df800387d45400607c5a0dddc51c01d28a6c1237d454034e14d6ddfdc51c047a753c3237d4540a021776cdfdc51c010a2c6ce257d45409f35e444e0dc51c0a5619dcf257d45401697f441e0dc51c06be2d3522f7d4540bcfd03f6e2dc51c0946181542f7d4540a4bb35fae2dc51c08363e0ca237d4540
  bbox:
  - -71.4517833
  - 42.9774331
  - -71.4508305
  - 42.9782716
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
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

# 85002777 — Hoyt Shoe Factory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, text+photos)

Two identical brick shoe factories facing across Silver St, each original 220x43ft, regularly spaced 18/18 sash arched masonry openings granite sills, flush brick, slightly pitched roofs deep overhang exposed rafters; five-story 70ft projecting central tower on front (south #1 1892, north #2 1895), arched tower bays 9/9/blind, granite beltcourse above fourth story, arcaded corbeling, steep slate hip tower roof shed dormers iron cresting; #1 enlarged north additions incl. NE wing, office annex/machine shop; #2 small additions. Photo 1 (both towers across Silver/Lincoln) viewed.

## Match decision

Chosen b0accf56 v2 score38.5 dist1.5 area2807.8 (#1+additions) + 69b386f8 v2 area1122.9 dist24.8 (#2, 68x14.5m + tower). REJECTED 5c9c313f 1294m2 N-S block east 16m (1919/Kimball Carriage side, not in nomination) and ce8536bb east block.
Identity: confident complex: Factory#1 north b0accf56 score38.5 dist1.5 enlarged outline + Factory#2 south 69b386f8 (68m block + north tower projection = 220x43ft + tower) across Silver St; both contributing, primary GERS=#1.
Anchor = primary footprint ring vertex-mean (-71.451217000, 42.977632375), never the NRHP point [-71.45081300099997, 42.97743054600005].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at 0.0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, crosses/clocks as documented; lettering not modelled.

Heights eave 14.0 m / total 21.3 m from nomination form and photo proportion.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 85002777 Hoyt Shoe Factory
Judge agent: 9a88571b-4fcf-400b-b18a-a0aa1f555398
Final scores: 4/4/4/4/4 = 4.0
Verdict: PASS
Largest discrepancy: Replace flat main roof caps with the documented slightly pitched roofs, deep overhang and exposed rafters.
footprintProblem: complex

Both identical factories across Silver St modelled, each 220 ft block with five-story projecting central tower, steep slate hip, beltcourse and shed dormer, matching the two-tower photo.
Regular arched sash rhythm (24 bays/facade, four stories) and arched tower bays are consistent; granite beltcourse and corbel band present.
Factory #1 north/NE additions and office annex fill the enlarged outline; rejected east blocks correctly excluded.
Main roofs are flat slabs, iron cresting missing, and only one dormer per tower; otherwise silhouette and identity are confident.
