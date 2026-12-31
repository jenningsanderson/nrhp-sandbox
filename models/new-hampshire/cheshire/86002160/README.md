---
nrhp_ref: 86002160
name: Veterans' Memorial Hall
state: new-hampshire
county: cheshire
city: Richmond
address: NH 32
gers_id: ef1c84cd-6a97-4955-9a50-664d76e27416
overture_version: 2
status: finished
held_reason: null
lon: -72.2688863
lat: 42.765011924999996
eave_height_m: 5.4
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002160.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002160.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002160
sculpt: sculpt.py
anchor:
  lon: -72.2688863
  lat: 42.765011924999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000061490389371152c07c235faeea614540096ccec1331152c029e384aee96145407522c154331152c087698423ed614540ccfff51b371152c06e693524ee61454061490389371152c07c235faeea614540
  bbox:
  - -72.2690146
  - 42.7649439
  - -72.268758
  - 42.76508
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002160 — Veterans' Memorial Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 / survey text read; Photos PDF p.1 viewed)

Evidence read/seen: NPS Text Section 7 + Photos p.1 viewed. 1837 Universalist meeting house, 1.5 stories, 40x52ft frame, clapboard, slate low-pitch gable, granite foundation, shed-roofed 17x39ft rear (west) addition asphalt shingles, two chimneys (front ridge + through addition at rear wall). Front (east, NH32): two Greek Revival doors with sidelights up wide granite steps, three 12/8 gallery windows (center louvered), three 12/12 gable windows, entablature/pediment. Sides identical: three 12/16 windows with blind Gothic arch tympana, water table, entablature. Rear addition: 5 2/2 west windows, south door+window. Photo: white, sign lettering not modelled, bell tower removed (not modelled).
MATCH confident: top candidate ef1c84cd score52.3 dist12.7m name-sim 1.00 'Veterans Memorial Hall', 223.6m2 19.2x11.9m vs documented 40ft width and 52+17ft length compressed inside footprint (main u-4.4..9.6, addition u-9.6..-4.4). Anchor=footprint ring vertex-mean.

## Match decision

Chosen GERS `ef1c84cd-6a97-4955-9a50-664d76e27416` v2, score 52.3, dist 12.7 m,
area 223.6 m², sources OpenStreetMap, Microsoft ML Buildings.
Confident (exact name + distance + size).
Anchor = footprint ring vertex-mean (-72.2688863, 42.765011924999996), never the NRHP point
(-72.26864446099995, 42.76489020100007). Mapillary not used — NPS text/photos sufficient.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -10.1°), roof form per nomination/photo.
2. Openings/features: doors, windows, dormers per text/photo.
3. Refinement: bands/cornerboards, chimneys, steps/porch trim as documented; lettering not modelled.

Heights eave 5.4 m / total 8.1 m. Eave 5.4m/total 8.1m from 1.5-story form, 40ft width and photo proportion; Overture height 5.2m corroborates eave.
Wall [0.93, 0.92, 0.88, 1], roof [0.32, 0.35, 0.38, 1], accent [0.3, 0.3, 0.28, 1], clapboard texture.

## Judge reviews

# Judge review — 86002160 Veterans' Memorial Hall
Judge agent: 319c4a5d-81fa-4754-8bf3-9c615fc16828
Final scores: 4/4/3/4/4 = 3.8
Verdict: PASS
Largest discrepancy: Add sidelight/entablature detail and correct front-door/gallery alignment to photo; lettering remains omitted.
footprintProblem: none
1.5-story white clapboard meeting house with low gable, slate roof, granite base and shed-roof rear addition matches text/photo.
Two front doors, three gallery and three gable windows, and three tall side windows with Gothic tympana give correct bay rhythm.
Both chimneys present; wide steps present, but door sidelights, pediment detail and sign lettering are simplified/omitted.
Exact-name footprint dimensions closely match 40 ft width and compressed 52+17 ft length.
