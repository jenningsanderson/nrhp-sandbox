---
nrhp_ref: '00001627'
name: Relic Hall
state: idaho
county: franklin
city: Franklin
address: 111 E. Main St.
gers_id: d2857e25-bfbb-4cda-855f-40d43be864de
overture_version: 2
status: finished
held_reason: null
lon: -111.8008755
lat: 42.0173885
eave_height_m: 3.4
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001627.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001627.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001627
sculpt: sculpt.py
anchor:
  lon: -111.8008755
  lat: 42.0173885
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000015376e313ff35bc0054eb6813b02454048dc63e943f35bc06556ef703b024540601e32e543f35bc09085e810380245402d793c2d3ff35bc0317daf213802454015376e313ff35bc0054eb6813b024540
  bbox:
  - -111.80102
  - 42.017336
  - -111.800731
  - 42.017441
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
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

# 00001627 — Relic Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1937 one-story Rustic peeled-log hall, 70x40 ft, side-gabled cedar-shingle roof with exposed log rafter ends, raised river-rock/concrete foundation with cement water table, symmetrical south front: four sets of paired double-hung windows (two each side of center entrance), projecting entrance gable on log-pole porch (three 10-in poles each corner on cobblestone bases), pair of half-log doors with transoms, 'Relic Hall 1937' sign in entrance gable (lettering not modelled), identical east/west gable ends with central paired sash below smaller paired fixed windows, three paired windows on north rear. Photo 1 (south front) viewed.

## Match decision

Chosen GERS is Overture-named 'Franklin Relic Hall', corrected score 54.0, dist 3.2 m, area 271.2 m2, 23.9x11.6 m vs nomination 70x40 ft (21.3x12.2 m) plus porch; margin over next candidate (29.9). NOTE: supplied idaho-matches.json scores/distances are systematically shifted ~118 m SE (shapely scale-origin bug in match_from_cache.py); all scores/distances in this tranche were recomputed from the same Overture 2026-12-16.0 cache (overture-idaho-part39.json) against the NRHP point.
Chosen GERS `d2857e25-bfbb-4cda-855f-40d43be864de` v2, corrected score 54.0, dist 3.2 m,
area 271.2 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.8008755, 42.0173885), never the NRHP point
(-111.80080504499995, 42.01746945900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u=east, v=north),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 3.4 m / total 6.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps: Window bars, log texture and sign lettering not modelled; unseen elevations follow Section 7.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Awaiting independent judge. No judge scores claimed.
