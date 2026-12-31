---
nrhp_ref: '66000634'
name: Sequoyah's Cabin
state: oklahoma
county: sequoyah
city: Akins
address: OK 101, in Sequoyah's Cabin State Park
gers_id: 80f1f9af-0861-4290-98a8-88b571d718b8
overture_version: 1
status: finished
held_reason: null
lon: -94.65183558
lat: 35.5142994
eave_height_m: 2.6
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000634.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000634.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000634
sculpt: sculpt.py
anchor:
  lon: -94.65183558
  lat: 35.5142994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000d03f115b8a957c028277f9cd5c14140723e2b1fb8a957c00529c297d3c14140f6acb541b7a957c01133a083d3c1414019106b3bb7a957c033315d88d5c141400d03f115b8a957c028277f9cd5c14140
  bbox:
  - -94.6518629
  - 35.5142674
  - -94.6518086
  - 35.5143314
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 66000634 — Sequoyah's Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1829 hewn-log cabin on original site, later enclosed by state brick shelter (shelter not the named footprint); minor roof/floor restoration. Photo 1 viewed: actual cabin under shelter, horizontal log walls, door at right of front, small window left; photo 2 is the separate 1855 addition (porch, north end chimney) and is NOT modelled. Gable roof form/orientation inferred from cabin type + footprint; no dimensions in nomination.

## Match decision

Chosen GERS `80f1f9af-0861-4290-98a8-88b571d718b8` v1, score 55.0, dist 141.4 m,
area 32.4 m², sources OpenStreetMap. named footprint 'Sequoyah\'s Cabin' score55.0 (polygon-overlap 1.00 + name-sim 1.00), dist141.4m to park point; 6.9x4.8m/32m2 cabin, larger 256m2 cand1 rejected as shelter/caretaker complex.
Anchor = footprint ring vertex-mean (-94.65183558, 35.51429940), never the NRHP point
(-94.65225914123505, 35.51303242657621).
## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°, see sculpt.py),
   roof/tower massing per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos
   (inferred items flagged in Evidence/sculpt.py comments).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, sign bands as
   documented; lettering not modelled.

Heights eave 2.6 m / total 4.3 m from nomination storeys/dimensions and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.42, 0.3, 0.2, 1] ROOF [0.4, 0.34, 0.26, 1]
ACCENT [0.16, 0.14, 0.12, 1] texture wood. Gaps/inference are flagged in held_reason and
Evidence above; unseen elevations follow the documented rhythm. Mapillary not
used — NPS text/photos were sufficient except where substitute/not-digitized
evidence is explicitly flagged.

## Judge reviews

# Judge review - 66000634 (independent judge, ok2-3/4, separate from sculptor)

Scores: 4/3/3/4/5 = 3.80
Verdict: PASS
Largest discrepancy: brick shelter correctly omitted but gable orientation/chimney are inferred, not documented
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7 + Photos from sculptor cache (cache-ok2-3/cache-ok2-4) vs render of candidate.gltf; README match decision checked. Identity_held / not-digitized flags carried where sculptor recorded them - not upgraded by this judge.

Small hewn-log cabin (6.9x4.8m named footprint) with horizontal log courses, door/window and gable roof matches photo 1; 1855 addition correctly excluded. Regression/detail: openings simple/regular, no invented porch/dormers; chimney is the only undocumented silhouette element.
