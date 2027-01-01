---
nrhp_ref: '80002073'
name: Olson, Oscar, House
state: minnesota
county: isanti
city: Braham
address: 309 Beechwood
gers_id: a02e181d-fba2-452b-acf3-9d94e049aab9
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.168313
lat: 45.725904
eave_height_m: 6.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002073.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002073.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002073
sculpt: sculpt.py
anchor:
  lon: -93.168313
  lat: 45.725904
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a6aa1acec64a57c0e83baefce8dc46401efb592cc54a57c0b3ccc75ae8dc46404894ac79c44a57c034cd85dbebdc4640d0436d1bc64a57c0693c6c7decdc4640a6aa1acec64a57c0e83baefce8dc4640
  bbox:
  - -93.1683841
  - 45.7258409
  - -93.1682419
  - 45.7259671
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80002073 — Olson, Oscar, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless labelled text-only)

1914 two-story Colonial Revival frame house, bevel siding, two-story entrance portico on columns with pediment, large three-part windows, corner pilasters, bay windows, central entry with sidelights, central second-story balcony/door flanked by oval windows, shutters on west front, two interior chimneys piercing gable roof (south ridge end and rear). Front west.

## Match decision

Chosen GERS `a02e181d-fba2-452b-acf3-9d94e049aab9` v4, score 21.4, dist 18.6 m,
area 99.2 m², sources Microsoft ML Buildings. REASSIGNED: top candidate af55cadd (score29.9,10.1m,61.7m2,11.6x7.8) north is likely garage (text: garage immediately northeast); chosen a02e181d score21.4 dist18.6m area99.2m2 11.1x14.0m house size/layout convergence. identity_held.
Anchor = footprint ring vertex-mean (-93.16831300, 45.72590400), never the NRHP point
(-93.16830943999997, 45.72613274400004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.1×14.0 m block on footprint axes
   (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage masses as documented; lettering not modelled.

Heights eave 6.4 m / total 8.8 m from nomination form and
photo proportion. Gaps/inference: Portico/balcony simplified; oval windows discs; bay extent inferred. Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient
(except text-only label above where stated).

## Judge reviews

# Judge review — isanti 80002073

Judge: mn16j (separate judge, did not sculpt; session 56ca4466-4153-498f-ba53-1d9c543e3f2a). Evidence: nomination Section 7 + Photos from cache-mn16 (text-only where README labels it), README match decision, render of candidate.gltf vs photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/2.5/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: reassigned identity unproven and two-story portico pediment degenerate; bay windows/shutters missing
footprintProblem: unsure-match

Critique: Two-story frame house, central entry/balcony door, oval discs, three-part-scale front windows, columns/rail and two chimneys present. Portico does not read as photo pediment. Detail: regular windows, oval windows present, no signage expected.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; HELD models need a fix round addressing the largest discrepancy, then separate re-judge.
