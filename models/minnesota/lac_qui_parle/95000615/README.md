---
nrhp_ref: '95000615'
name: Dawson Armory and Community Building
state: minnesota
county: lac_qui_parle
city: Dawson
address: 676 Pine St.
gers_id: fbeb51ee-f30d-4d68-8ea5-7a4105736dbd
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.05563505
lat: 44.92919435
eave_height_m: 8.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000615.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000615.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000615
sculpt: sculpt.py
anchor:
  lon: -96.05563505
  lat: 44.92919435
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008f4d976a8b0358c000c974e8f47646408bb9b596930358c0358012faf4764640e4d308a2930358c0c317dcc5ea764640e867ea758b0358c08e603eb4ea7646408f4d976a8b0358c000c974e8f4764640
  bbox:
  - -96.0558858
  - 44.9290376
  - -96.0553843
  - 44.9293511
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000615 — Dawson Armory and Community Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless labelled text-only)

1923 Late Romanesque Revival armory/community building, approx 116x110ft, reddish-brown brick, limestone trim, three-part south front with recessed central entrance flanked by three-bay projecting wings, brick parapet with stone coping, ARMORY limestone panel, buttressed entrance bay, three rounded-arch garage doors in east wing, rounded-arch first-story windows west wing, rectangular upper windows, flat roof south administrative half, gabled asphalt roof north drill-hall half with ridge ventilators, tall chimney. Front south.

## Match decision

Chosen GERS `fbeb51ee-f30d-4d68-8ea5-7a4105736dbd` v2, score 90.0, dist 0.0 m,
area 1363.6 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, margin 66.9; 39.5x34.7m vs documented 35.4x33.5m. Identity confident.
Anchor = footprint ring vertex-mean (-96.05563505, 44.92919435), never the NRHP point
(-96.05561665799996, 44.92918299300004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 39.5×34.7 m block on footprint axes
   (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage masses as documented; lettering not modelled.

Heights eave 8.2 m / total 10.6 m from nomination form and
photo proportion. Gaps/inference: Wing projection simplified within footprint; lettering not modelled; ventilators simplified. Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient
(except text-only label above where stated).

## Judge reviews

# Judge review — lac_qui_parle 95000615

Judge: mn16j (separate judge, did not sculpt; session 56ca4466-4153-498f-ba53-1d9c543e3f2a). Evidence: nomination Section 7 + Photos from cache-mn16 (text-only where README labels it), README match decision, render of candidate.gltf vs photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3.5/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: three-part south front with recessed centre and projecting three-bay wings not modelled - flat slab front
footprintProblem: none

Critique: Flat south half + gabled drill-hall north half, three arched garage doors east, arched west windows, upper rectangular row, chimney and ridge ventilators present. Footprint ~12% over documented 116x110ft. Detail: regular upper windows, ARMORY panel blank, buttresses token.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; HELD models need a fix round addressing the largest discrepancy, then separate re-judge.
