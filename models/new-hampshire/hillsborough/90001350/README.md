---
nrhp_ref: 90001350
name: Grasmere Schoolhouse
state: new-hampshire
county: hillsborough
city: Goffstown
address: 87 Center St.
gers_id: f9f61632-9c75-4b92-aa5c-0db35addaf07
overture_version: 2
status: finished
lon: -71.5455317
lat: 43.021777687
eave_height_m: 7.8
total_height_m: 17.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001350.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001350.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001350
sculpt: sculpt.py
anchor:
  lon: -71.5455317
  lat: 43.021777687
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008f801b73e8e251c020274c18cd824540fe5a0300ece251c0f1ea6690cc824540e7bc10bcebe251c0f3107cc2c8824540a0b426cceae251c05e7fb7e5c88245402f41fcb2eae251c08832af7ec7824540e83baefce8e251c0e1911dc0c7824540c4ef0115e9e251c0d525e318c9824540e322522ee8e251c0abd4473bc98245408f801b73e8e251c020274c18cd824540
  bbox:
  - -71.5456543
  - 43.0217131
  - -71.5454212
  - 43.021884
publishable: true
held_reason: null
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

# 90001350 — Grasmere Schoolhouse #9 and Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1889 Queen Anne 2.5-story wood school/town hall, T-plan: main block ~55x40ft long elevation to Center St, central projecting pavilion+tower, clapboard/shingle/patterned boards, slate jerkin-head gable w/ copper cresting, doubled facade windows, ends 4x 6/6 per floor, pavilion 3 doors under triple-arcade gable portico on square fluted columns, 3 upper pavilion windows (center arched), pavilion hip roof, 3-stage tower: flared slate base w/ 3-part window, open belfry semicircular arch each face shingled, tall pyramidal slate roof copper finial/weathervane.

## Match decision

confident: point-in-footprint, score 106.7, Overture name 'Grasmere Town Hall'. Chosen GERS `f9f61632-9c75-4b92-aa5c-0db35addaf07` v2, score 106.7,
dist 0.0 m, area 267.3 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.545531700, 43.021777687), never the NRHP
point (-71.54554147199997, 43.02182379800007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at 5°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys/dormers, porch/steps, parapets as documented; lettering not modelled.

Heights eave 7.8 m / total 17.2 m. Eave 7.8/total 17.2m tower: 2.5-story form + photo proportion; Overture height 6.8m is main-block scale only.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 90001350 Grasmere Schoolhouse #9 and Town Hall
Judge agent: separate judge (0db914d1-74fc-45a4-a69a-e93bf23dbe0f)
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Main roof is a plain gable; add the documented jerkin-head ends and copper cresting, and make the portico a true triple arcade.
footprintProblem: none
T-plan main block, central pavilion and three-stage tower with pyramidal slate roof and finial read clearly vs photos.
Doubled facade windows, four windows per floor on ends, three pavilion doors and arched centre upper window are correct.
Portico, brackets and cornice are present but arcade/fluting and patterned shingle boards are token.
Point-in-footprint named match; 17.8x13.1 m block plus pavilion fits the ~55x40 ft nomination plan.
