---
nrhp_ref: 79000197
name: St. Anne Church
state: new-hampshire
county: coos
city: Berlin
address: 58 Church St.
gers_id: cbcdf925-79b4-41fe-9684-e3476eb1e82e
overture_version: 2
status: finished
lon: -71.17749535
lat: 44.47296375
eave_height_m: 10.5
total_height_m: 26.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000197.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000197.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000197
sculpt: sculpt.py
anchor:
  lon: -71.17749535
  lat: 44.47296375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000589d8b7560cb51c0db3d2fcb8d3c46401878ee3d5ccb51c09f7829d0823c46403e1b5eb557cb51c0af33cf5b863c46407e40fbec5bcb51c0ebf8d456913c4640589d8b7560cb51c0db3d2fcb8d3c4640
  bbox:
  - -71.1777624
  - 44.4727421
  - -71.1772283
  - 44.4731854
publishable: true
held_reason: null
footprint_problem: none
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
  sculptor_agent: 62cf5d5f-4370-4086-85ad-2a82b2210c73
  judge_agent: 666637e7-2c6d-45e4-990a-145782ca0a8a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000197 — St. Anne Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (finalize sets); awaiting independent judge. No judge scores claimed.
Identity: confident.

## Evidence (Section 7 read; Photos PDF viewed)

1900 red-brick Romanesque/Victorian church, granite foundation, long gabled slate nave roof, two square front towers (left pressed-metal belfry+steeple, right unadorned after statue removal), recessed arcaded porch with 3 double doors + tower doors, belt course, central 3-part round stained-glass window flanked by niches, circular brick motif, dentil rake, cross+orb, tower tall arched windows (1 lower, 2 staggered upper), 7 narrow double round-head side windows, small rotunda sacristy at altar end. Front (south) facade photo viewed.

## Match decision

Top candidate cbcdf925 score56.4 dist0.9m area1072.7 named 'St. Anne Hall' (OSM alias for St Anne Church at same coords, class church); 25.0x42.3m rectangle = monumental nave+towers. REJECT 409af2db First Baptist 136.7m. Confident.
Chosen GERS `cbcdf925-79b4-41fe-9684-e3476eb1e82e` v2, score 56.4, dist 0.9 m,
area 1072.7 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.177495350, 44.472963750), never the NRHP point
(-71.17761643599994, 44.472870717000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 28.6°,
   25.0×42.3 m frame), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/pinnacles as
   documented; lettering not modelled.

Heights eave 10.5 m / total 26.0 m from nomination form and
photo proportion (see sculpt.py docstring). Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 79000197 St. Anne Church
Judge agent: separate judge 666637e7-2c6d-45e4-990a-145782ca0a8a
Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Central window is one arch, not the documented 3-part round stained-glass window; subdivide it and add dentil rake.
footprintProblem: none

Named candidate at 0.9m, 25.0x42.3m rectangle fits nave+towers; identity confident.
Two square front towers with only the left carrying belfry+steeple, recessed 3-arch porch and cross match the front photo.
Seven tall round-head side windows, staggered tower windows, belt course and rotunda sacristy are all present.
Red brick/slate palette is correct; niches and circular motif are approximated but legible.
