---
nrhp_ref: 86002165
name: Goss, Ossian Wilbur, Reading Room
state: new-hampshire
county: belknap
city: Laconia
address: 188 Elm St.
gers_id: 53a39548-afd5-414f-ad42-35a488e25455
overture_version: 4
status: finished
held_reason: null
lon: -71.466120843
lat: 43.549207629
eave_height_m: 4.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002165.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002165.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002165
sculpt: sculpt.py
anchor:
  lon: -71.466120843
  lat: 43.549207629
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000800000015a2e826d6dd51c0091c64ed4ac64540059ceff1d3dd51c07a47d7964bc64540edd286c3d2dd51c0441a70f14bc6454029024125d3dd51c08445459c4ec6454087fe092ed6dd51c0e43911b34dc64540279aacf6d5dd51c074fa30314cc64540f26c4551d6dd51c0d90759164cc6454015a2e826d6dd51c0091c64ed4ac64540
  bbox:
  - -71.4662059
  - 43.5491616
  - -71.465989
  - 43.549274
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: ebad1fea-9c32-445c-a9c0-86fed5a1c00c
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002165 — Goss, Ossian Wilbur, Reading Room

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF photo 1 viewed)

1-story red brick L-plan reading room at Elm/Franklin: reading room parallel Franklin with E/W gable ends each dominated by tall triple window (15/15 centre, 6/6 flanks, segmental arch) + small attic window, wing perpendicular south to Franklin with continuous Elm St east facade, shed-roof vestibule-porch on east, 3-sided bay on west, slate gables with brick parapet gable ends, deep box cornices, tall brick chimney on wing rear slope, north facade 3 double 6/6 windows, south gable 3 windows. Photo 1 (east/Elm) viewed.

## Match decision

CONFIDENT: score35.2 with margin (next 14.9), dist4.8m, 146.9m2 L/wedge outline at Elm/Franklin corner matching L-plan; unnamed ML footprint.
Chosen GERS `53a39548-afd5-414f-ad42-35a488e25455` v4, score 35.2, dist 4.8 m, area 146.9 m².
Anchor = footprint ring vertex-mean (-71.466120843, 43.549207629), never the NRHP point (-71.46602606999994, 43.54931645400006).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at -90°, front at +v).
2. Openings/features: doors/windows/bays per Section 7 and photo 1.
3. Refinement: bands/cornices, chimneys, columns/porch/steps, clocks/spires as documented; lettering not modelled.

Heights eave 4.4 m / total 7.0 m from nomination form and photo proportion.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 86002165 Goss, Ossian Wilbur, Reading Room
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Split triple gable windows into 15/15 center with 6/6 flanks and detail brick parapet gables.
footprintProblem: none
L-plan reading room and south wing with vestibule and west bay match corner footprint.
East/west triple windows, north double windows and south gable windows are in right places but merged/generic.
Flagpole, chimney, shed vestibule and bay pyramid are documented silhouette details.
Confident L/wedge outline at Elm/Franklin; footprint 4.
