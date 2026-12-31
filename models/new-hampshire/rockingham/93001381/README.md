---
nrhp_ref: 93001381
name: Wiggin Memorial Library
state: new-hampshire
county: rockingham
city: Stratham
address: Jct. of Portsmouth Ave. (NH 101) and Stratham Rd., SE corner
gers_id: 66771062-8dd6-4297-a94b-f0d82f03e2dd
overture_version: 2
status: finished
held_reason: null
lon: -70.91134912999999
lat: 43.0251432
eave_height_m: 3.8
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001381.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001381.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001381
sculpt: sculpt.py
anchor:
  lon: -70.91134912999999
  lat: 43.0251432
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000caba247351ba51c05aa038db37834540ac3f1dea52ba51c0ad50a4fb39834540dbd726ba53ba51c0e3699ec83883454070c50fdf53ba51c0848f77fd38834540fff2244454ba51c0075a26683883454010a331a454ba51c0c6e061da378345407bb5487f54ba51c090fbb1a43783454093af5f0b55ba51c08be255d636834540b22a679453ba51c0cdf1c0b634834540caba247351ba51c05aa038db37834540
  bbox:
  - -70.9114407
  - 43.0250462
  - -70.9112213
  - 43.025207
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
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

# 93001381 — Wiggin Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1912 one-story rectangular rubble-stone library, split granite trim, slate gable roof, two cross gables front and rear, projecting NW portico 4 monolithic granite Doric columns/architrave on 5-step stereobate, recessed porch door flanked 1/1 sash, flanking pavilions triple windows segmental arches, ends two windows flanking chimney corbelled rising ~3ft above ridge, rear triple groups x3, basement windows, water table. Photos 1 front NW and 2 side/rear viewed.

## Match decision (confident)

Chosen GERS `66771062-8dd6-4297-a94b-f0d82f03e2dd` v2, score 62.4, dist 2.6 m,
area 156.7 m². Top candidate score 62.4, dist 2.6m, 156.7m2, named Stratham Historical Society (present use of Wiggin Library), gabled. REJECTED f55328bf Stratham Fire Department 1588m2 behind it, named in nomination as separate rear building.
Anchor = footprint ring vertex-mean (-70.91134912999999, 43.0251432), never the NRHP point
(-70.91123113599997, 43.02518288600004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 36°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps and documented detail;
   lettering not modelled.

Heights eave 3.8 m / total 6.6 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 93001381 Wiggin Memorial Library
Judge agent: 8747b610-6435-4fc4-a684-32b6f9d18342
Scores: M/O/F/Mat/FP = 4/4/4/4/4 = 4.0
Final scores: 4/4/4/4/4 = 4.0
Verdict: PASS
Largest discrepancy: Trim the cross-gable roofs into valleys against the main roof so their ridges stop spiking through the rear slope as isolated triangles.
footprintProblem: none
One-story rectangular stone block, slate main gable and front/rear cross gables match Section 7 and Photo 1; portico with four granite columns, architrave, stereobate and five steps is the right silhouette.
Triple segmental-arch windows in both front pavilions, recessed door flanked by sash, rear triple groups, end window pairs and basement windows are all modelled with regular rhythm.
End chimneys rise about 0.9m above the ridge, matching the documented roughly 3ft, and water-table/cornice bands are present.
Rubble-stone wall colour with split-granite trim and blue-grey slate is appropriate; texture carries the variegated stone the flat colour cannot.
Confident named match (2.6m, Stratham Historical Society) and model area/extent sit well inside the 156.7m2 footprint; fire station correctly excluded.
