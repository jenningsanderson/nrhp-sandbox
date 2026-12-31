---
nrhp_ref: "86001145"
name: House at 527 Pine
state: arizona
county: mohave
city: Kingman
address: 527 Pine St.
gers_id: c1fdc8b8-f197-4c20-a735-e1021b9bc20f
overture_version: 2
status: held
held_reason: "awaiting re-judge after stage-5 fix; stone lower story, clapboard 3rd-story/gable windows, posted porches each side of front, rock retaining wall; duplicate-GERS identity with 86001110 flagged unresolved (outside assigned dirs)"
lon: -114.04949506
lat: 35.19213260
eave_height_m: 6.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001145.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001145.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001145
sculpt: sculpt.py
anchor:
  lon: -114.04949506
  lat: 35.19213260
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000918543ca2a835cc05e81e84999984140ba1bfadd2a835cc0be5b0f15999841401f0ce13d2c835cc0816b38769a984140543310702d835cc06502d946979841406101a7d22a835cc04951c2a794984140c15197312a835cc060bb6a54969841407f34f7eb29835cc08adef30d96984140c126214729835cc02f0384c597984140918543ca2a835cc05e81e84999984140
  bbox: [-114.0496483, 35.1920366, -114.0493944, 35.1922138]
---

# 86001145 — House at 527 Pine

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

1917 S.T. Elliott Craftsman Bungalow, stone/wood, 35x58ft, random-stone foundation, clapboard 3rd story, low-pitch gable shingle roof, boxed open bracketed eaves, multi-lite casement/double-hung windows, porch each side of front facade, broad eaves/multi-lite windows, rock retaining wall (inventory pp.1-2, photo). Text not digitized.

## Match decision

Chosen GERS `c1fdc8b8-f197-4c20-a735-e1021b9bc20f` v2, score 37.3, dist 2.7 m,
area 233.3 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score37.3 d2.7m area233.3 margin18.9; rect 18.9x13.4 fits 58x35ft plan.
Anchor = footprint ring vertex-mean (-114.04949506, 35.19213260), never the NRHP point
(-114.04950435299997, 35.19201571700006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.4×17.7 m block on footprint axes (u at -121.4°,
   front at +v), gable_u roof, 2 floor(s), eave 6.8 m / total 8.6 m.
2. Openings/features: front bays [0.2, 0.5, 0.8], door at t=0.5, 4
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (sideporches), documented features in sculpt.py Stage 3,
   foundation band; wall texture stone, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): stone lower story, clapboard 3rd-story/gable windows, posted porches each side of front, rock retaining wall; duplicate-GERS identity with 86001110 flagged unresolved (outside assigned dirs). Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.
