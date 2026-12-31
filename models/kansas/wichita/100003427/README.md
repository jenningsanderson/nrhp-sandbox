---
nrhp_ref: '100003427'
name: Municipal Auditorium and City Hall
state: kansas
county: wichita
city: Leoti
address: 201 N. 4th St.
gers_id: ee45fc48-6ee1-49e3-a52d-f8269e120385
overture_version: 2
status: finished
held_reason: null
lon: -101.35799308333333
lat: 38.48271775
eave_height_m: 5.9
total_height_m: 6.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003427.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003427.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003427
sculpt: sculpt.py
anchor:
  lon: -101.35799308333333
  lat: 38.48271775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000032fa1bfee45659c0af6b6a8fcd3d4340e06f6a56ec5659c0d2890453cd3d434099a9ff62ec5659c0769373bdc83d43401d1b26bfea5659c087a2409fc83d43401d1b26bfea5659c0d645c0d7c63d4340af601bf1e45659c047e7fc14c73d434032fa1bfee45659c0af6b6a8fcd3d4340
  bbox:
  - -101.3581779
  - 38.4826307
  - -101.3577235
  - 38.4828357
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
  sculptor_agent: aafbf1bd-dfc5-4b64-93aa-00ec25b45383
  judge_agent: 8aeb3918-cebe-450b-83a8-64b4b02f9ec3
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100003427 — Municipal Auditorium and City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1939-42 one-story restrained Moderne WPA building, 127x70 ft, buff native limestone smooth-cut blocks in running bond, water table, angled parapet cap, flat concrete roof. Overlapping volumes: taller auditorium mass (19-ft ceiling, about 2 ft taller) north/west, lower city hall/fire station south, SW void where city hall west wall steps back 20 ft. West auditorium facade symmetrical: central 12-ft stone entry portal, paired doors, glass-block sidelights, one 4-horizontal-pane metal window each side, octagonal stone above each, sign band above entry. South city-hall facade ten openings: grouped windows, city hall entrance, fire office entrance, two historic wooden garage doors (6 rows x 5 panels, glass third row) at east, slightly projecting. North facade five pilasters with openings between (many infilled/smaller); east/alley six openings. Transite vent tubes to flat roof. Photos embedded in Text PDF viewed (west/south/east/north); Photos PDF is a not-digitized placeholder PNG.

## Match decision

Chosen GERS score 90.0 point-in-footprint, dist 0.0 m, area 814.7 m2, margin 66.7 over next candidate (23.3, 171.1 m2). Footprint 39.6x22.7 m matches nomination 127x70 ft (38.7x21.3 m) plus parapet/steps; name 'Museum of the Great Plains' is current use in nomination. Identity confident.
Chosen GERS `ee45fc48-6ee1-49e3-a52d-f8269e120385` v2, score 90.0, dist 0.0 m, area 814.7 m².
Anchor = footprint ring vertex-mean (-101.35799308333333, 38.48271775), never the NRHP point (-101.35801899999996, 38.48276800000008).

## Model / stages / palette / heights

1 Massing: taller auditorium box north (u -16..23.5, v -3.5..13, 6.5 m) + lower city-hall/fire box south (u -7.4..23.5, v -9.6..-3.5, 5.9 m), flat roof slabs, SW inset void preserved. 2 Openings: west portal + flanking windows, stepped city-hall west windows, south ten-opening rhythm incl. two wide garage doors, north pilaster-bay windows, east doors/windows. 3 Refinement: parapet/water-table bands, north+south pilasters, entry sign band (lettering not modelled), steps, roof vent tubes. Palette buff limestone / grey flat roof / dark-red doors-window frames from photos.

Heights eave 5.9 m / total 6.65 m. Eave 5.9m city-hall parapet / total 6.65m auditorium parapet from 19-ft auditorium ceiling + structure and photo proportion; Overture height 5.6m corroborates.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 100003427

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: west sign band is a plain dark-red accent slab and the south pilasters are misplaced at the internal volume junction instead of the south facade; flat roof slabs are dark gray rather than pale concrete
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3. Independent judge, stage-3 candidate.gltf render compared with nomination Section 7 and cached photos; sculpt.py not edited.

Evidence: Section 7 + embedded west/south/east/north photos (muni-montage) vs render-100003427. Taller auditorium + lower city-hall/fire volumes, SW inset void, flat roofs/parapets, west portal with flanking windows and disc stones, south ten-opening rhythm with two large red garage doors at east, north pilasters and roof vent tubes all read correctly. Buff limestone WALL=[0.78,0.66,0.47] ashlar with dark-red doors matches photos. Footprint 39.6x22.7 m vs documented 127x70 ft, point-in-footprint score 90. Regression/detail: openings regular by facade, garage-door panel/glass-row detail simplified, sign lettering absent, no chimney/dormer documented.
