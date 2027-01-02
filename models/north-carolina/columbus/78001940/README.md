---
nrhp_ref: '78001940'
name: Powell House
state: north-carolina
county: columbus
city: Fair Bluff
address: Main and Orange Sts.
gers_id: 8046c393-2208-4cc5-964c-0db4163f7542
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues; assumptive nearest <=25m score 29.7<34, close second candidate
lon: -79.04066665
lat: 34.31192265
eave_height_m: 3.3
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001940.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001940.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001940
sculpt: sculpt.py
anchor:
  lon: -79.04066665
  lat: 34.31192265
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e1a41fc399c253c0c225112bed2741404698a25c9ac253c0fcefd297ef27414086f425659cc253c0625f5738ee2741406338e85c9bc253c0dc734f0dea274140c4edd0b098c253c034cd85dbeb274140b856201f99c253c0ec2ef598ed274140e1a41fc399c253c0c225112bed274140
  bbox:
  - -79.0407956
  - 34.3118302
  - -79.0405695
  - 34.3119993
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.2
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 2.0
  - 2.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
    iteration continues; assumptive nearest <=25m score 29.7<34, close second candidate
  sculptor_agent: aa2f9093-c217-4ccc-a148-09c0e44236ff nc5
  judge_agent: e4794f6a-e495-4267-b29f-36df2de4d897 coordinator (did not sculpt; sculptor
    tranches nc4/nc5; respawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001940 — Powell House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Powell House / Wooten-Powell / The Trading Post, ca.1803 original two equal rooms, vernacular Federal, rambling one-story frame building with several mid-to-late 19th-century additions in stages, east side of Main St at Orange St corner, Fair Bluff. Two contributing buildings in listing; matched footprint modelled only.

Evidence quality: NPS Text/Photos PDFs in cache-shared are the 22,151-byte
"not yet digitized" placeholder for this ref (checked 2026-12-31 tranche);
description above is from the NC HPO nomination text extract / nomination
summary retrieved by web search, not from NPS photos. No photos viewed;
colours are conventional for the documented materials and flagged as inference
where not documented. Mapillary not used.

## Match decision

Chosen candidate 0: score 29.7, dist 10.3 m, area 212.8 m2, ML height 4.83 m; irregular L-shaped ML outline (16.2x6.4 m bar + 12.3x8.8 m wing in footprint frame) matches 'rambling one-story with staged additions'. Nearest <=25 m assumptive, identity_held: candidate 1 (241.9 m2 plain rectangle, 13.0 m, ML height 2.57 m) is a close alternative and could be the second contributing building or a store; shape/height convergence favours candidate 0.
Chosen GERS `8046c393-2208-4cc5-964c-0db4163f7542` v4, score 29.7, dist 10.3 m,
area 212.8 m², sources ['Microsoft ML Buildings'], Overture ML height 4.833502292633057.
Anchor = footprint ring vertex-mean (-79.04066665, 34.31192265), never the NRHP point
(-79.04046070099997, 34.311864945000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 22.1°),
   roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; inferred
   rhythm on undocumented elevations follows the documented pattern.
3. Refinement: cornice/foundation bands, chimneys, porch/portico, steps as
   documented; lettering not modelled.

Heights eave 3.3 m / total 5.1 m from storey count and
nomination/photo proportion (see sculpt.py SPEC note). Gaps/inference are
flagged in held_reason and the match decision above.

## Judge reviews

Awaiting independent judge (separate agent; no JUDGE.md written by sculptor).
