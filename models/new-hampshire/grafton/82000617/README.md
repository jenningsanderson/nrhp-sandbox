---
nrhp_ref: 82000617
name: Ashland Railroad Station
state: new-hampshire
county: grafton
city: Ashland
address: 39 Depot St.
gers_id: 36c0bded-c2f4-492f-8642-fa88101655c6
overture_version: 4
status: finished
held_reason: null
lon: -71.634179
lat: 43.6906088
eave_height_m: 3.7
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000617.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000617.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000617
sculpt: sculpt.py
anchor:
  lon: -71.634179
  lat: 43.6906088
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000017efc7ed97e851c061a92ee065d845401f1494a295e851c08ba4dde863d84540967840d994e851c061a92ee065d845408f53742497e851c066321ccf67d8454017efc7ed97e851c061a92ee065d84540
  bbox:
  - -71.634273
  - 43.690549
  - -71.634085
  - 43.690668
publishable: true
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
  sculptor_agent: a0597ff2-7592-4821-b8d2-41769d661726
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000617 — Ashland Railroad Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1869/1891 1-story wooden passenger station, post-beam clapboard brick/stone foundation, rectangle with shallow ticket-office projection SW + toilet rooms NE under 5.5ft slate hip-roof overhang, bays divided vertical boards large chamfered braces supporting eaves, tall 6/6 windows plain entablature, SW track facade central ticket bay ornamental shingled gable diamond, signal post, originally symmetrical 5 bays: flanking waiting-room doors, end windows; N bays later sliding freight door; side facades 2 bays, rear end bays + small 2/2 toilet windows, rooms 11ft. Photo: hip roof, braces, boarded openings, trackside.

## Match decision

Chosen top 36c0bded 9.4m 99.5m2 13.1x7.7m = 44x25ft plan in nomination map. REJECTED ef54ca0b 'BERNSEN GALLERY' train_station class: that is the 1849 freight station across Depot St converted to gallery/residence, not the passenger station.
Chosen GERS `36c0bded-c2f4-492f-8642-fa88101655c6` v4, score 30.6, dist 9.4 m,
area 99.5 m², name None, sources Microsoft ML Buildings.
Identity: confident (nearest, 44ft plan matches; Bernsen freight station rejected).
Anchor = footprint ring vertex-mean (-71.6341790, 43.6906088), never the NRHP point
(-71.63398167399998, 43.690569348000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -30°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 3.7 m / total 6.9 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82000617 Ashland Railroad Station
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 4/4/3/4/4 = 3.8
Verdict: PASS
Largest discrepancy: Eave braces are vertical boxes, not chamfered diagonal braces; angle them to the hip overhang.
footprintProblem: none
One-story station, shallow ticket projection, toilet projection and deep slate hip overhang match photo/plan.
Five-bay track facade, waiting-room doors, freight door and tall sash are correctly arranged.
Ornamental ticket-bay gable and signal post are present; board-and-batten bay divisions are weak.
44ft plan matches footprint; freight-station neighbour correctly rejected.
