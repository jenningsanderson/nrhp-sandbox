---
nrhp_ref: "82001650"
name: Ortiz House
state: arizona
county: yuma
city: Yuma
address: 206 S. 1st Ave.
gers_id: ef5da309-c950-42b3-92dd-d1f9251a168a
overture_version: 2
status: held
held_reason: "awaiting independent judge; score>=34 nearest; footprint approximates main element, rear additions not separately footprinted."
lon: -114.62114200
lat: 32.72314083
eave_height_m: 3.4
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001650.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001650.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001650
sculpt: sculpt.py
anchor:
  lon: -114.62114200
  lat: 32.72314083
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000039807edfbfa75cc0aff490df915c4040553431b8c1a75cc0c7365fdb915c4040553431b8c1a75cc0cf3351df8d5c404027439fd9bfa75cc0c92e62e98d5c404039807edfbfa75cc0aff490df915c4040
  bbox: [-114.6211987, 32.7230796, -114.6210846, 32.7232017]
---

# 82001650 — Ortiz House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1901 one-story unburned adobe, main element 45x40ft plus rear additions, plastered walls, corrugated V-crimp metal gabled roofs ridge parallel to front, symmetrical front of three bays each a pair of French doors with transom, corbelled chimneys, louvered gable ventilators, front porch removed. Photo: east elevation, raised on terrace. Nomination Text and Photos PDFs fetched to tranche cache-az2-3 and read/viewed (photo contact sheet). Mapillary not used.

## Match decision

Chosen GERS `ef5da309-c950-42b3-92dd-d1f9251a168a` v2, score 35.4, dist 4.6 m,
area 142.3 m², height 6.085685729980469, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
score>=34 nearest; footprint approximates main element, rear additions not separately footprinted.
Anchor = footprint ring vertex-mean (-114.62114200, 32.72314083), never the NRHP point [-114.62103530199994, 32.72310230200003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.5×10.7 m frame (u at -90.0°, front E at +v);
   modelled main mass u -6.3..6.4, v -4.8..5.1 — openings placed on modelled
   walls, not the footprint bounding box, where the footprint is merged/oversize.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: bands/cornices, porch/arcade/loggia, chimneys, parapets as documented; lettering not modelled.

Heights eave 3.4 m / total 5.3 m from nomination dimensions, story count and
photo proportion. Palette wall [0.85, 0.78, 0.66, 1], roof [0.62, 0.64, 0.66, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
