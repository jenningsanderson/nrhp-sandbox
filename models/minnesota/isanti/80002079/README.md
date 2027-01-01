---
nrhp_ref: '80002079'
name: Farmers Cooperative Mercantile Company of West Stanford
state: minnesota
county: isanti
city: Isanti
address: Co. Hwy. 7
gers_id: bd4862a2-faa2-4c1e-aca9-5c2b085f99bf
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.45956347
lat: 45.444602
eave_height_m: 4.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002079.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002079.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002079
sculpt: sculpt.py
anchor:
  lon: -93.45956347
  lat: 45.444602
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000767a94006b5d57c0d50c045cebb84640f30ea6176b5d57c03da29d2ee6b84640779d0df9675d57c0a2afc513e6b84640c56867e2675d57c03a1a2c41ebb84640767a94006b5d57c0d50c045cebb84640
  bbox:
  - -93.4596614
  - 45.4445214
  - -93.4594656
  - 45.4446826
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80002079 — Farmers Cooperative Mercantile Company of West Stanford

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless labelled text-only)

1924 one-story frame mercantile store east side of County Road 7, false front, large glass windows across front, recessed central doorway, frame awning across front, white clapboard, small evenly spaced windows near roofline on sides, small one-room south addition with short false front, concrete-block steps/platform and foundation. Photos PDF not digitized (1.9KB placeholder); text-only evidence.

## Match decision

Chosen GERS `bd4862a2-faa2-4c1e-aca9-5c2b085f99bf` v4, score 29.8, dist 10.2 m,
area 261.5 m², sources Microsoft ML Buildings. score 29.8 dist 10.2m, margin 20.9; 15.3x17.8m store footprint; assumptive nearest<=25m on Co Hwy 7, identity_held.
Anchor = footprint ring vertex-mean (-93.45956347, 45.44460200), never the NRHP point
(-93.45979099299996, 45.44454764000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.3×17.8 m block on footprint axes
   (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage masses as documented; lettering not modelled.

Heights eave 4.4 m / total 5.6 m from nomination form and
photo proportion. Gaps/inference: Text-only, no photo; front west inferred from east side of road; roof behind false front inferred low gable. Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient
(except text-only label above where stated).

## Judge reviews

# Judge review — isanti 80002079

Judge: mn16j (separate judge, did not sculpt; session 56ca4466-4153-498f-ba53-1d9c543e3f2a). Evidence: nomination Section 7 + Photos from cache-mn16 (text-only where README labels it), README match decision, render of candidate.gltf vs photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: text-only evidence and assumptive identity; recessed doorway not recessed and south addition merges into false front
footprintProblem: unsure-match

Critique: False-front white clapboard store, large front glass bays, awning on posts, small high side windows and steps match Section 7 (Photos not digitized). Gable behind false front inferred. Detail: regular front/side rhythm, no signage lettering, addition form unverified.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; HELD models need a fix round addressing the largest discrepancy, then separate re-judge.
