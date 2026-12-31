---
nrhp_ref: 87001419
name: Winchester Town Hall
state: new-hampshire
county: cheshire
city: Winchester
address: Main St.
gers_id: 94bc415a-fb37-43a9-8458-8423b4de0e57
overture_version: 3
status: finished
held_reason: null
lon: -72.38344411666667
lat: 42.77289291666667
eave_height_m: 8.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001419.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001419.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001419
sculpt: sculpt.py
anchor:
  lon: -72.38344411666667
  lat: 42.77289291666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000dd32969f8a1852c0f0cb4f60f0624540184b47ef8a1852c0af2479aeef6245408f954eda8a1852c07ab5920cef624540fb905ca38a1852c05c12b1d2ee624540b2625d818d1852c0350708e6e86245409b406c448b1852c0ae71ec8fe6624540ead21ade871852c02df07096ed62454043d3c89d881852c0f74c405dee62454037dd578a891852c026135c51ef624540545227a0891852c0b5e1b034f0624540847703168a1852c0f62c639ef0624540dd32969f8a1852c0f0cb4f60f0624540
  bbox:
  - -72.3836368
  - 42.7726612
  - -72.3832927
  - 42.7729681
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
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

# 87001419 — Winchester Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Evidence read/viewed: NPS Section 7 (detailed) + Photos 1-2 (NE gable+tower, NW facade). Brick Gothic Revival town hall: tall 1.5-story main block, gabled NE end with brick parapet/chimney, hipped SW end with small louvered gable, slate roof, high brick basement, stone watertable; 4-story octagonal tower at north corner, stone 4th story with paired trefoil openings, crenelated brick parapet, Tudor-arch entry. Long NW/SE facades 7 bays, shallow buttresses, tall leaded double windows; NE gable tall central 3-level window.

## Match decision

CONFIDENT: 94bc415a score60.9 dist4.1m area413.0m2 name 'Winchester Town Hall' exact; next candidate Conant Library 34.3m rejected as separate building.
Chosen GERS `94bc415a-fb37-43a9-8458-8423b4de0e57` v3, score 60.9, dist 4.1 m, area 413.0 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.38344411666667, 42.77289291666667), never the NRHP point (-72.38331123499995, 42.77279132500007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 45°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps as documented; lettering not modelled.

Heights eave 8.0 m / total 11.0 m from nomination form and photo proportion (see sculpt.py SPEC note). Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 87001419 Winchester Town Hall
Judge agent: 319c4a5d-81fa-4754-8bf3-9c615fc16828
Final scores: 3/4/3/4/4 = 3.6
Verdict: PASS
Largest discrepancy: Add hipped SW end with louvered gable and differentiate stone tower fourth story with trefoil openings on all faces.
footprintProblem: none
Brick Gothic Revival long block, 7-bay facades with tall leaded windows, buttresses, stone watertable and octagonal crenelated north tower are recognizable.
NE gable tall window, tower Tudor entry and parapet chimney present; one tall bay is omitted on each long facade.
Model roof is gabled both ends, missing documented hipped SW end; tower stone story/trefoils are not differentiated around tower.
Exact-name footprint at 4.1 m gives strong fit despite tower extending beyond main rectangle.
