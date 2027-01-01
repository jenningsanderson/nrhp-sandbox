---
nrhp_ref: '80002075'
name: Linden Barn
state: minnesota
county: isanti
city: Isanti
address: Co. Hwy. 19
gers_id: 56629190-405d-49bf-8811-14265a6132dd
overture_version: 4
status: finished
held_reason: null
lon: -93.17660939
lat: 45.52112225
eave_height_m: 5.5
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002075.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002075.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002075
sculpt: sculpt.py
anchor:
  lon: -93.17660939
  lat: 45.52112225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a90df38a4c4b57c0735b6ca4b6c2464048b19245504b57c00835e8f0b5c24640c58d5bcc4f4b57c0cf2edffab0c24640c1d9f7f24c4b57c028ea7184b1c24640eab4c93c4d4b57c0c7a7b68ab4c246400e773fb84c4b57c0a45b0aa3b4c24640687a89b14c4b57c08cbd175fb4c24640742843554c4b57c0c174b570b4c24640a90df38a4c4b57c0735b6ca4b6c24640
  bbox:
  - -93.1767744
  - 45.521026
  - -93.176534
  - 45.5211988
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 4.0
  - 4.0
  - 3.0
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

# 80002075 — Linden Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless labelled text-only)

1914 large round barn, concrete-block walls 18ft high, conical variation of gambrel raised-seam metal roof terminating in cupola, six ground doorways and small square windows evenly spaced around, smaller square second-floor windows under roofline at wider intervals, adjacent redwood silo with gambrel hexagonal roof (photo).

## Match decision

Chosen GERS `56629190-405d-49bf-8811-14265a6132dd` v4, score 24.2, dist 15.8 m,
area 262.1 m², sources Microsoft ML Buildings. score 24.2 dist 15.8m nearest by far (next 56.1m), 18.8x19.1m round footprint area262m2; assumptive nearest<=25m on Co Hwy 19, identity_held.
Anchor = footprint ring vertex-mean (-93.17660939, 45.52112225), never the NRHP point
(-93.17634499599995, 45.52108022200008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.8×19.1 m block on footprint axes
   (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage masses as documented; lettering not modelled.

Heights eave 5.5 m / total 10.5 m from nomination form and
photo proportion. Gaps/inference: Gambrel-cone simplified two cones; silo at east footprint bump; openings around circumference simplified. Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient
(except text-only label above where stated).

## Judge reviews

# Judge review — isanti 80002075

Judge: mn16j (separate judge, did not sculpt; session 56ca4466-4153-498f-ba53-1d9c543e3f2a). Evidence: nomination Section 7 + Photos from cache-mn16 (text-only where README labels it), README match decision, render of candidate.gltf vs photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4.5/4/4/3/4 = 3.90
Verdict: PASS
Largest discrepancy: silo rendered near-black vs redwood and roof is smooth cones rather than conical-gambrel raised-seam form
footprintProblem: none

Critique: Round concrete-block barn, two-tier conical roof, cupola with finial, six doorways, evenly spaced square windows at two levels and adjacent hexagonal-roof silo strongly match photo; round footprint is identity-convergent despite assumptive score. Detail: regular radial openings, cupola correct.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; HELD models need a fix round addressing the largest discrepancy, then separate re-judge.
