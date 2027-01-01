---
nrhp_ref: '80002078'
name: District No. 1 School
state: minnesota
county: isanti
city: Isanti
address: Off Co. Hwy. 7
gers_id: 1b542cde-f432-4edc-86a7-99f181307ec6
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.44395317
lat: 45.5217891
eave_height_m: 3.8
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002078.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002078.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002078
sculpt: sculpt.py
anchor:
  lon: -93.44395317
  lat: 45.5217891
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d0b4c4ca685c57c00a25389ac8c246404111e6d1685c57c021ff7167cbc2464094652daa6a5c57c0bcc3375ecbc24640ed6877a36a5c57c0a5e9fd90c8c24640d0b4c4ca685c57c00a25389ac8c24640
  bbox:
  - -93.4440103
  - 45.5217458
  - -93.443896
  - 45.5218324
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80002078 — District No. 1 School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless labelled text-only)

1874 one-story gable-roofed school approx 26x32ft facing north, square bell tower at north end with brackets, overhanging hip roof, sawn arched trim/pendants on louvered belfry, two four-panel doors with transoms on north facade, concrete steps full width, plaque between doors, fanlight in gable, evenly spaced double-hung windows east/west/south with green shutters, chimney at south gable end (photo).

## Match decision

Chosen GERS `1b542cde-f432-4edc-86a7-99f181307ec6` v4, score 38.4, dist 1.6 m,
area 83.6 m², sources Microsoft ML Buildings. score 38.4 dist 1.6m, margin 35.1; 8.9x9.6m vs documented 7.9x9.8m. Identity confident.
Anchor = footprint ring vertex-mean (-93.44395317, 45.52178910), never the NRHP point
(-93.44402891799996, 45.52175006200008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.9×9.6 m block on footprint axes
   (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage masses as documented; lettering not modelled.

Heights eave 3.8 m / total 6.2 m from nomination form and
photo proportion. Gaps/inference: Belfry louvers simplified arched panels; shutters dark-green accent. Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient
(except text-only label above where stated).

## Judge reviews

# Judge review — isanti 80002078

Judge: mn16j (separate judge, did not sculpt; session 56ca4466-4153-498f-ba53-1d9c543e3f2a). Evidence: nomination Section 7 + Photos from cache-mn16 (text-only where README labels it), README match decision, render of candidate.gltf vs photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: bell tower is solid box with single arch, not louvered belfry with brackets/sawn pendants; footprint wider than documented 26ft
footprintProblem: none

Critique: Gable school, north bell tower with hip cap, two north doors, plaque, fanlight disc, green-shuttered regular side windows, south chimney and full-width steps present. Mean below bar on tower detail. Detail: windows regular, flagpole matches photo.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; HELD models need a fix round addressing the largest discrepancy, then separate re-judge.
