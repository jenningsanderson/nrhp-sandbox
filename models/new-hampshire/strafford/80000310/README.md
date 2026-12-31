---
nrhp_ref: 80000310
name: Free Will Baptist Church
state: new-hampshire
county: strafford
city: New Durham
address: Ridge Top Road
gers_id: dd0c6983-5fd2-4e64-a22e-55df8b7084ab
overture_version: 4
status: finished
lon: -71.1586776
lat: 43.4003047
eave_height_m: 4.6
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000310.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000310.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000310
sculpt: sculpt.py
anchor:
  lon: -71.1586776
  lat: 43.4003047
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000165ffe5426ca51c0a02c21c43ab34540cfaf9c7326ca51c02d3185bd3fb34540804e9c3729ca51c02d0373993fb34540fd9d921829ca51c0a1fe0ea03ab34540165ffe5426ca51c0a02c21c43ab34540
  bbox:
  - -71.1587657
  - 43.4002266
  - -71.1585896
  - 43.4003827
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
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 0b6cf77a-5eef-429e-bbf1-8d9450ebb49a
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000310 — Free Will Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1819 one-story 3-bay rectangular post-and-beam, gable roof, clapboard, gable front to road, broad gable facade pilasters/box cornice/massive triangular pediment, paired brackets, center recessed 6-panel door flanked by pilasters, 12/12 sash shuttered, two-level square clapboard belfry added 1869 (lower repeats cornice/pilasters/brackets; upper louvered, lattice balustrade, pyramidal corner posts with spheres), 2 chimneys. Photo viewed: white church, dark roof/shutters, tall two-stage tower with pinnacles.

## Match decision

REJECTED all tranche candidates (nearest 102 m, score 0, no name/address convergence; NRHP point ~65 m south of church). Reassigned in same Overture 2026-12-16.0 data to dd0c6983: 13.6x16.8 m ML footprint at published church location 43.40036,-71.15868 (56 Ridge Rd, north side of Ridge Rd), matching gable-front church plan. identity_held flag: reassignment beyond tranche candidates, verify in index.
Anchor = footprint ring vertex-mean (-71.1586776, 43.4003047), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -88.0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps/dormers as documented; lettering not modelled.

Heights eave 4.6 m / total 13.0 m from nomination form, stated dimensions and photo proportion.

## Judge reviews

# Judge review — 80000310 Free Will Baptist Church
Judge agent: separate judge
Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Reassigned footprint is unverified in index and broad triangular pediment is only a band; verify identity and build pediment/pilasters.
footprintProblem: unsure-match
White clapboard gable-front church with two-stage belfry, pinnacles and paired chimneys matches photo.
Centre door flanked by windows and regular side sash give correct 3-bay front reading.
Louvered upper belfry, rails and corner pinnacle cones capture silhouette.
Identity scrutiny: reassignment beyond tranche candidates at published location is plausible but not proven by name/address in footprint.
