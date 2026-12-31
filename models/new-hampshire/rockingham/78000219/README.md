---
nrhp_ref: 78000219
name: Sandown Old Meetinghouse
state: new-hampshire
county: rockingham
city: Sandown
address: Fremont Rd.
gers_id: 034bcf97-031d-4dbd-a858-cc0328c7c076
overture_version: 2
status: finished
lon: -71.1857004
lat: 42.93282915
eave_height_m: 6.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000219.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000219.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000219
sculpt: sculpt.py
anchor:
  lon: -71.1857004
  lat: 42.93282915
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002c9ca4f9e3cb51c0ea1ca8f864774540bc900e0fe1cb51c0555dd1f76477454028d1370ee1cb51c07de47beb6877454097dccdf8e3cb51c012a452ec687745402c9ca4f9e3cb51c0ea1ca8f864774540
  bbox:
  - -71.1857895
  - 42.9327688
  - -71.1856113
  - 42.9328895
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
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

# 78000219 — Sandown Old Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1773 two-story meetinghouse, uncoursed stone foundation, feathered clapboards, gable roof modillioned cornice returns, each elevation five bays, three doors, 16/12 sash molded casings cap-molded heads; south front paired ten-panel doors fluted pilasters triangular pediment dated 1773, west road entry double eight-panel doors transom pediment, east similar door, rear round-headed pulpit window between stories. Photo: white, west gable + south front, tall sash, pedimented doors, no tower/steeple.

## Match decision

confident: top 034bcf97 score90.0 point-in-footprint dist0 area191.0, rectangular 14.5x13.3m; margin huge.
Chosen GERS `034bcf97-031d-4dbd-a858-cc0328c7c076` v2, score 90.0, dist 0.0 m, area 191.0 m².
Identity: confident.
Anchor = footprint ring vertex-mean (-71.185700400, 42.932829150), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted blocks/roofs/tower per nomination (u at 0°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Materials/refinement: bands/cornices, chimneys, dormers, portico/steps,
   balustrade/lantern as documented; lettering not modelled.

Heights eave 6.8 m / total 10.6 m from nomination form/storeys and
photo proportion; no Overture height used.
Unseen elevations follow the documented rhythm; inference flagged above.

## Judge reviews

# Judge review — 78000219 Sandown Old Meetinghouse
Judge agent: 19617e68-2d07-4263-b3ad-713e4eb43603
Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Gable-end elevations have 3 bays not the documented five, and end pediment slabs are misoriented; add end windows and rotate pediments
footprintProblem: none
Two-story white clapboard meetinghouse, gable roof, no tower/steeple, three pedimented doors and rear round-headed pulpit window are correct and recognisable.
Front/back five-bay rhythm with tall sash is regular; cornice and stone foundation bands present.
Ends carry only door plus two windows per floor versus 'each elevation five bays' and the photo's fuller gable end; attic gable window present.
Exact rectangular point-in-footprint match; identity confident.
