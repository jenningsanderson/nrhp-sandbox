---
nrhp_ref: 87002069
name: Prescott, Benjamin Franklin, House
state: new-hampshire
county: rockingham
city: Epping
address: Prescott Rd.
gers_id: 0c0227d9-4222-4022-a3ab-a70e2dca6260
overture_version: 4
status: finished
lon: -71.097788463
lat: 43.050670675
eave_height_m: 7
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002069.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002069.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002069
sculpt: sculpt.py
anchor:
  lon: -71.097788463
  lat: 43.050670675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000007f0710143c651c0facf9a1f7f86454067f8aaf042c651c0c0d7c68e7c864540e949f48d43c651c0f05b63867c8645406cb5e27643c651c06956b60f79864540c765dcd440c651c0920376357986454044faedeb40c651c085494cab7c864540790db04541c651c09d8b1aa77c864540e564e25641c651c042c417377f86454007f0710143c651c0facf9a1f7f864540
  bbox:
  - -71.0978732
  - 43.0505695
  - -71.097707
  - 43.0507573
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 87002069 — Prescott, Benjamin Franklin, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.
Identity: assumptive identity_held reassigned plan-match.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1875 Second Empire, main block 2.5-story ~40x30ft 3x2 bays, connected ell 20x30ft 1.5-story centered rear north, granite/brick foundations slope exposed basement north/east, bellcast mansard asphalt both sections, 3 brick stove chimneys corbelled caps, south facade 3 bays center emphasized central gable dormer + porch bellcast roof, paneled corner boards/cornice/soffits, diagonal siting Prescott Rd; carriage barn secondary contributing. Photo south+west viewed (bay window west, porch columns, arched dormers, shutters).

## Match decision

REJECTED top 12997e23 59.6m2 dist2.4 - ell/carriage-barn sized rectangle, too small for 40x30 main+ell. Reassigned 0c0227d9 222m2 dist18.5m score21.5: outline main 13.1x11.7m + centered north ell 8.3x8.6m exactly matches 40x30 + 20x30ft plan; rejected 99cd2ff7/8ddc7b5a north barn complexes (noncontributing replacements). Assumptive identity_held.
Anchor = footprint ring vertex-mean (-71.097788463, 43.050670675), never the NRHP point (-71.09809417999998, 43.05054038800006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 2.2deg, 13x20m frame), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/dormers as documented; lettering not modelled.

Heights eave 7 m / total 10.5 m from nomination form and
photo proportion. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 87002069 Prescott, Benjamin Franklin, House
Judge agent: b9dd215c-4307-4040-a905-e8d665c42193
Scores: M/O/F/Mat/FP = 4/3/4/3/4 = 3.60
Final scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Ell and east elevations are largely blank and dark shutters are missing; fenestrate the ell, add second-story east windows and shutters.
footprintProblem: unsure-match

Main block plus centered rear ell fill the footprint in the documented 40x30 ft + 20x30 ft plan; mansard-with-deck roofs on both sections.
South 3-bay facade with larger central dormer, porch on columns, steps, west bay window and three chimneys match text/photo.
Bellcast mansard curve and arched dormer tops are simplified to hip roof and generic dormers.
Cream weatherboard and dark asphalt palette plausible; exposed-basement slope not modelled.
Identity assumptive reassignment, but plan dimensions converge exactly; rejected candidates were ell/barn-sized or noncontributing barns.
