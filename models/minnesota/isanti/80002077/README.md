---
nrhp_ref: '80002077'
name: Svenska Mission Kyrka i Sodre Maple Ridge
state: minnesota
county: isanti
city: Brahm
address: Co. Hwy. 1
gers_id: b9c8e5b8-aad4-4724-810a-facd791667bd
overture_version: 4
status: finished
held_reason: null
lon: -93.32793143
lat: 45.66615058
eave_height_m: 3.9
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002077.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002077.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002077
sculpt: sculpt.py
anchor:
  lon: -93.32793143
  lat: 45.66615058
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007e58ca8dfd5457c0b9a57ad745d546405bde0b82fd5457c0191648f542d54640bb31981afc5457c0a8d02f0043d54640144ceb25fc5457c0dc1f39e345d546407e58ca8dfd5457c0b9a57ad745d54640
  bbox:
  - -93.3279757
  - 45.6661059
  - -93.3278872
  - 45.6661953
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80002077 — Svenska Mission Kyrka i Sodre Maple Ridge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless labelled text-only)

1897 simple Gothic Revival Swedish Mission church, one story white narrow clapboard, gable roof with central chimney, double-hung pointed-upper-sash windows evenly spaced east/west/south, pointed motif above double four-panel doors, three steps with metal railing (photo). Front north gable end inferred from window elevations.

## Match decision

Chosen GERS `b9c8e5b8-aad4-4724-810a-facd791667bd` v4, score 31.1, dist 8.9 m,
area 65.4 m², sources Microsoft ML Buildings. score 31.1 dist 8.9m nearest by far (next 99.3m), 6.9x9.9m small church; assumptive nearest<=25m on Co Hwy 1, identity_held.
Anchor = footprint ring vertex-mean (-93.32793143, 45.66615058), never the NRHP point
(-93.32808787399995, 45.66611177900006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 6.9×9.9 m block on footprint axes
   (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage masses as documented; lettering not modelled.

Heights eave 3.9 m / total 6.6 m from nomination form and
photo proportion. Gaps/inference: Front orientation inferred; gothic windows simplified pointed kind. Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient
(except text-only label above where stated).

## Judge reviews

# Judge review — isanti 80002077

Judge: mn16j (separate judge, did not sculpt; session 56ca4466-4153-498f-ba53-1d9c543e3f2a). Evidence: nomination Section 7 + Photos from cache-mn16 (text-only where README labels it), README match decision, render of candidate.gltf vs photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: double four-panel doors modelled as single gothic opening; pointed motif above doors and step railing missing
footprintProblem: none

Critique: Small white clapboard gable church, gothic windows evenly spaced on sides/rear, central chimney and front steps match photo. Assumptive match but nearest by far and size/form converge. Detail: regular gothic rhythm, no invented tower.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; HELD models need a fix round addressing the largest discrepancy, then separate re-judge.
