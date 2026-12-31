---
nrhp_ref: 02000168
name: James, Benjamin, House
state: new-hampshire
county: rockingham
city: Hampton
address: 186 Towle Farm Rd.
gers_id: 15d3abd5-c890-44f2-9c82-840cf41699c5
overture_version: 4
status: finished
lon: -70.861901075
lat: 42.94385675
eave_height_m: 5.6
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000168.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000168.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000168
sculpt: sculpt.py
anchor:
  lon: -70.861901075
  lat: 42.94385675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006118b0e42ab751c0008c67d0d078454015257c4a29b751c091aee309ce7845404bf95ae127b751c0ddcf29c8cf784540624cfa7b29b751c04dadad8ed27845406118b0e42ab751c0008c67d0d0784540
  bbox:
  - -70.861993
  - 42.9437878
  - -70.8618091
  - 42.9439257
publishable: true
held_reason: null
footprint_problem: too-big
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

# 02000168 — James, Benjamin, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

c.1723 Benjamin James House, 2.5-story side-gabled center-chimney (chimney removed c.1881), main 36'6x26', facade south 3-over-5 bays, projecting pedimented entrance vestibule center, elongated 9/6-type windows flanking, 3 small upper windows under shallow eave, gable ends 2 bays with attic 6/6, clapboards to near ground over stone foundation, wood shingle roof. Two-story ell extending east elevation is separate footprint ddb85f9f, not modelled. Photos viewed (weathered unpainted clapboard).

## Match decision

Identity: confident (ell separate GERS not modelled). Top 15d3abd5 score38.8 dist1.2m area111.2 12.3x9.2m - main house, confident (nomination 11.1x7.9m, ML oversize). Second ddb85f9f dist4.1m is the east ell, rejected as main; 4915cc06 south is shed/other.
Chosen GERS `15d3abd5-c890-44f2-9c82-840cf41699c5` v4, score 38.8, dist 1.2 m,
area 111.2 m². Anchor = footprint ring vertex-mean
(-70.861901075, 42.94385675), never the NRHP point (-70.86182833399994, 42.943875063000064).

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof forms per nomination (frame u at -50°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tower/belfry/dormers as documented.

Eave 5.6/total 8.5m: 7ft+6ft ceilings + attic, photo proportion; no chimney (removed c.1881). Unseen elevations follow documented rhythm. Mapillary not used.

## Stage 5 fix

5. Rear (north) elevation given 4 lower + 3 small upper openings in the documented rhythm (was blank); main block shrunk to documented 36'6x26' (11.1x7.9 m) modelled inside the oversize 12.3x9.2 m ML footprint, vestibule front flush with footprint edge, stone foundation band added. Footprint oversize itself remains an Overture issue, noted not hidden.

## Judge reviews

# Judge review — 02000168 James, Benjamin, House
Judge agent: 30ed97ee-0195-41e3-abd5-bd66e1e0d86e (separate judge)
Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Rear (north) elevation is completely blank and the footprint is oversize (12.3x9.2 m vs documented 36'6x26'); add rear openings and note/shrink the ML oversize.
footprintProblem: too-big
Side-gabled 2.5-story massing, pedimented center vestibule, 3 small upper facade windows over 4 elongated lower windows plus door give the documented 3-over-5 facade.
Gable ends carry 2 bays plus attic window and, correctly, no chimney (removed c.1881); weathered clapboard color matches the photo.
The east two-story ell is a separate footprint and rightly not modelled, but that leaves the model reading as the main block only.
Blank rear elevation and the ~27% oversize footprint area keep this below the bar.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Overture footprint remains ~27% oversize vs documented 36'6x26' and the separate east ell is unmodelled; footprint correction is owed upstream.
footprintProblem: too-big
Rear elevation now has 4 lower + 3 small upper openings in regular rhythm (inferred from facade, labelled as such) and the block is shrunk to documented size inside the ML footprint with stone foundation band.
Facade 3-over-5, pedimented vestibule, gable bays and absent chimney unchanged; no window-regularity or silhouette regression vs stage 3.
Improvement vs prior 3.40; held-back item is the oversize footprint itself, honestly noted not hidden.
