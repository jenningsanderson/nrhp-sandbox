---
nrhp_ref: '94001196'
name: Santa Cruz Catholic Church
state: arizona
county: pima
city: Tucson
address: 1220 S. Sixth Ave.
gers_id: 44e61498-b3f0-4e07-bd13-533680a6958d
overture_version: 3
status: finished
held_reason: null
lon: -110.96898449
lat: 32.20655644
eave_height_m: 8.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001196.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001196.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001196
sculpt: sculpt.py
anchor:
  lon: -110.96898449
  lat: 32.20655644
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000009504f23600be5bc0d1330752731a404061a7583508be5bc0dd3de53d731a40409747ed3408be5bc060da8184721a40404349923108be5bc07a7077d66e1a40402d72f49d04be5bc0dfabb1df6e1a4040b21a01cb00be5bc044e7ebe86e1a40407dd92c4d00be5bc0d9a6c2e96e1a404077a62b3300be5bc06e6699ea6e1a40409504f23600be5bc0d1330752731a4040
  bbox:
  - -110.969251
  - 32.2065075
  - -110.9687622
  - 32.2066443
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.5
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

# 94001196 — Santa Cruz Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text Section 7 + Photos viewed. 1916-19 Santa Cruz Catholic Church, Spanish Colonial Revival with Islamic nuances, long rectangular basilica adjoined by convento courtyard (convento excluded), mud-adobe plastered white walls, low-slope roof behind flat parapets with perforations and baroque finials, minaret-like bell tower at east entry, arched masonry entries, stained-glass windows, small dome over west altar added c.1940, compound wall excluded.

## Match decision

score 55.4 dist 9.6m area 682.8m2 named Santa Cruz Catholic Church exact name; nearer 383m2 parish-scale neighbour rejected; 46x15m basilica strip. Chosen GERS `44e61498-b3f0-4e07-bd13-533680a6958d` v3, score 55.4, dist 9.6 m,
area 682.8 m², sources ['OpenStreetMap']. Anchor = footprint ring vertex-mean
(-110.96898449, 32.20655644), never the NRHP point (-110.96892153699997, 32.20642213100007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15×44 m modelled block on footprint axes
   (u at -90°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/parapets, porches, chimneys and defining features as documented;
   lettering not modelled (blank sign bands where documented).

Palette wall [0.94, 0.92, 0.88, 1] / roof [0.78, 0.74, 0.66, 1] / dark-glass accent [0.08, 0.11, 0.16, 1], texture stucco.
Heights eave 8.2 m / total 11.0 m — Eave 8.2m/total 11.0m nave, tower to ~17m in build, photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient (or, where text not digitized, photos).

## Judge reviews

# Judge — 94001196 Santa Cruz Catholic Church

Scores: 3.5/4/3.5/4.5/4 = 3.90
Verdict: PASS
Largest discrepancy: minaret-like bell tower is too squat and short versus the photo, where it rises slim and well above the nave
footprintProblem: none

## Critique
Named exact-match basilica strip, white plaster walls, low-slope roof behind parapets, arched stained-glass rhythm, arched entry, parapet finials, altar dome and tower with cone/rod are legible; convento/compound wall excluded as stated. Tower proportions are the main defect; dome/finials read well.

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front + opposite renders of candidate.gltf compared with nomination Section 7/photos in cache-az7-4 and README match notes. Renderer ignores wall texture color, so palette scored from sculpt.py/README; painter-sort bowtie shards distinguished from geometry as noted.

## Regression / detail check
Regression/detail: arched openings regular, dark stained glass; bowties painter-sort. Flat roof pale inset; no unevidenced chimney/dormer/signage. Finials/dome documented, silhouette otherwise intact.
