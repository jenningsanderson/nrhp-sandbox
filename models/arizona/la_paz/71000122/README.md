---
nrhp_ref: '71000122'
name: Old Presbyterian Church
state: arizona
county: la_paz
city: Parker
address: SW of Parker on 2nd Ave.
gers_id: 5bb37038-e717-46a5-a300-e296001c61c7
overture_version: 4
status: finished
held_reason: null
lon: -114.312005
lat: 34.1147305
eave_height_m: 3.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000122.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000122.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000122
sculpt: sculpt.py
anchor:
  lon: -114.312005
  lat: 34.1147305
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006a317898f6935cc0cf2edffab00e4140b6662b2ff9935cc0cf2edffab00e4140b6662b2ff9935cc0bf2b82ffad0e41406a317898f6935cc0bf2b82ffad0e41406a317898f6935cc0cf2edffab00e4140
  bbox:
  - -114.312084
  - 34.114685
  - -114.311926
  - 34.114776
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 2f7fa391-ab15-431a-bc75-2260fba9de14
  judge_agent: 2fbceb75-052c-4080-ac0a-11f4cd2650c8
  fix_agent: 37bbdf27-c7c8-42b9-a64e-8d93eda2f7b0
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000122 — Old Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1917 plastered adobe-brick church, 43x24 ft, saddle (gable) roof, wooden belfry at east front end, brick chimney south of belfry, five double-hung windows each side, louvered vent at west rear, one-room rectangle without wings. Photos viewed (front/side with open belfry).

## Match decision

Chosen GERS `5bb37038-e717-46a5-a300-e296001c61c7` v4, score 51.4, dist 18.6 m,
area 146.5 m², sources Microsoft ML Buildings. score 51.4, dist 18.6 m, area 146.5 m2, polygon-overlap; margin 1.5 over 44.7 m2 neighbour rejected as far below documented 43x24 ft (95 m2) plan; chosen footprint 14.6x10.1 m is oversize in width, model built to documented 13.1x7.3 m centred on anchor. Identity moderate.
Anchor = footprint ring vertex-mean (-114.312005, 34.1147305), never the NRHP point
(-114.31218150582967, 34.1145378396911).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.1×7.3 m block on footprint axes (u at 0°,
   centre offset 0,0 m), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapets, chimneys, porch/belfry/vigas/steps as documented;
   lettering/signage text not modelled.

Heights eave 3.6 m / total 5.4 m from nomination form, documented
dimensions and photo proportion. Wall [0.82, 0.76, 0.66, 1], roof [0.35, 0.3, 0.26, 1], accent [0.25, 0.22, 0.2, 1],
texture stucco. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 71000122 Old Presbyterian Church

Independent judge (did not sculpt this model). Compared candidate.gltf render and sculpt.py against nomination Section 7 text and Photos PDF images in cache-az1-0, plus README match decision. Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: Overture footprint is wider (10.1 m) than the documented 24 ft (7.3 m) plan, so the documented-width model sits inside an oversize outline
footprintProblem: too-big

Gable-roofed one-room rectangle at documented 43x24 ft, five double-hung windows per side, east door, west louvered vent, open wooden belfry at the east front and brick chimney south of it all match Section 7 and the photo. Plastered-adobe tan walls and dark roof are plausible. Belfry cap/chimney proportions are simplified but silhouette (belfry, not spire) is right; window rhythm is regular with no regression. Footprint identity is moderate and width-oversize, hence footprint 3.

Regression/detail check: window regularity, silhouette details (belfry/spire, signage lettering not modelled, chimneys, dormers, cresting/vigas as applicable) checked against NPS text/photos above; complexity without evidence is flagged where present.
