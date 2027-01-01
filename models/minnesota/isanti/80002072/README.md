---
nrhp_ref: '80002072'
name: St. John's Lutheran Church
state: minnesota
county: isanti
city: Isanti
address: Co. Hwy. 5
gers_id: a54635f5-8acb-4a73-9fce-058a87fe3c4b
overture_version: 4
status: finished
held_reason: null
lon: -93.28742575
lat: 45.49970985
eave_height_m: 3.6
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002072.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002072.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002072
sculpt: sculpt.py
anchor:
  lon: -93.28742575
  lat: 45.49970985
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000019e027b3665257c0e20bee62f5bf4640c1e84da0635257c0d0fc2081f5bf46408643caaa635257c052312999f7bf4640dd3aa4bd665257c06440f67af7bf464019e027b3665257c0e20bee62f5bf4640
  bbox:
  - -93.2875208
  - 45.4996761
  - -93.2873307
  - 45.4997436
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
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

# 80002072 — St. John's Lutheran Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless labelled text-only)

1882 one-story frame Greek Revival church, white clapboard, shingled gable roof, chimney at south end, gable returns, small central north doorway with steps, round 1882 plaque in north gable, three evenly spaced segmental-arch windows each east/west side with closed wooden shutters (photo).

## Match decision

Chosen GERS `a54635f5-8acb-4a73-9fce-058a87fe3c4b` v4, score 37.7, dist 2.3 m,
area 104.1 m², sources Microsoft ML Buildings. score 37.7 dist 2.3m, margin 17.9; 7.5x14.8m fits small church, rejecting larger 247.8m2 building 20.2m north. Identity confident.
Anchor = footprint ring vertex-mean (-93.28742575, 45.49970985), never the NRHP point
(-93.28738002699998, 45.49965787100007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.8×7.5 m block on footprint axes
   (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage masses as documented; lettering not modelled.

Heights eave 3.6 m / total 5.8 m from nomination form and
photo proportion. Gaps/inference: Shutters as dark panels; plaque disc no numerals. ORIENTATION: nomination describes north gable facade with east/west side windows (long axis N-S) but Overture footprint is 14.8m EW x 7.5m NS; model rooted in footprint with west gable front, ridge EW, three windows north/south — judge to check identity/orientation. Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient
(except text-only label above where stated).

## Judge reviews

# Judge review — isanti 80002072

Judge: mn16j (separate judge, did not sculpt; session 56ca4466-4153-498f-ba53-1d9c543e3f2a). Evidence: nomination Section 7 + Photos from cache-mn16 (text-only where README labels it), README match decision, render of candidate.gltf vs photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3.5/3/4/4 = 3.70
Verdict: PASS
Largest discrepancy: closed wooden shutters and gable returns missing; door/plaque on west gable end vs nomination north wording
footprintProblem: none

Critique: Small white clapboard gable church, three segmental-arch windows each side, end chimney, steps and round gable plaque match photo. Detail: regular side rhythm, no invented tower/signage; shutter loss is main detail gap.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; HELD models need a fix round addressing the largest discrepancy, then separate re-judge.
