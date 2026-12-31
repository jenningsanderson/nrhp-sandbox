---
nrhp_ref: 819
name: Durgin, Gershom, House
state: new-hampshire
county: merrimack
city: Andover
address: 391 Franklin Hwy.
gers_id: 80464e2c-7296-4da8-b5d1-990430cf4b1a
overture_version: 1
status: finished
lon: -71.7703198
lat: 43.4430621
eave_height_m: 3.0
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001463.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001463.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001463
sculpt: sculpt.py
anchor:
  lon: -71.7703198
  lat: 43.4430621
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005b3c612e4ef151c0c12cfe00b5b84540a40ba0ce4bf151c015cf34bcb4b84540b0fe74a84bf151c084acb882b7b84540672f36084ef151c0310a82c7b7b845405b3c612e4ef151c0c12cfe00b5b84540
  bbox:
  - -71.7703968
  - 43.4430156
  - -71.7702428
  - 43.4431085
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 82f003b5-58c0-47ff-8a6a-9da2d04a24b0
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001463 — Durgin, Gershom, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.
Identity: assumptive (house/barn pair disambiguated by position/size).

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

c.1815 Cape, 1.5-story frame clapboard rectangular plan, granite foundation, standing-seam metal gable roof, two interior brick chimneys on ridge, five bays by two, south center entry six-panel door with four-pane transom, flat casings/cornerboards, close eaves, 9/6 first-story and 6/6 second-story sash, one-bay enclosed gabled entry pavilion centrally on east elevation; barn behind NE corner (separate footprint, not modelled). Photo viewed (south front, metal roof, two chimneys).

## Match decision

Chosen GERS `80464e2c-7296-4da8-b5d1-990430cf4b1a` v1, score 30.3, dist 9.7 m,
area 109.8 m², sources OpenStreetMap.
REASSIGNED within top pair: chosen 80464e2c 109.8m2 11.7x9.4m dist9.7m as house (five-bay Cape plan); REJECTED top ed20471f 78.9m2 8.7x9.1m dist9.3m NE of house as the 2.5-story barn described behind NE corner. identity_held: assumptive nearest-pair convergence, scores 30.3 vs 30.7.
Anchor = footprint ring vertex-mean (-71.7703198, 43.4430621), never the NRHP point
(-71.77013132199994, 43.44301524900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at -4.4°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/sign/semaphore as documented; lettering not modelled.

Heights eave 3.0 m / total 5.6 m. Eave 3.0m/ridge 5.6m from 1.5-story Cape form and photo proportion.
Unseen elevations follow the documented rhythm; merged-footprint subdivisions
and assumptive identity are flagged above. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 00001463 Durgin, Gershom, House
Judge agent: separate judge (session 0495193e-2956-499a-8070-784d2540f5b3)
Scores: M/O/F/Mat/FP = 4/4/4/4/3 = 3.80
Final scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: East entry pavilion projects beyond footprint; verify house-vs-barn pair and pull pavilion inside plan if footprint is authoritative.
footprintProblem: unsure-match
Five-bay Cape front, centre door/transom, close-eaved metal gable and two ridge brick chimneys match photo.
Chosen 11.7x9.4m block is plausibly house vs NE barn by size/position, but scores were near-tied so identity stays assumptive.
Openings regular on all elevations; granite band present. No invented dormers/porch; pavilion is documented though overhanging.
