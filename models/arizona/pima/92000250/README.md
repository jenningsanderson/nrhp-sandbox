---
nrhp_ref: '92000250'
name: Schwalen--Gomez House
state: arizona
county: pima
city: Tucson
address: 217 N. Melwood Ave.
gers_id: db242b74-e3d1-45a6-bede-69db9c725feb
overture_version: 2
status: finished
held_reason: null
lon: -110.98780762
lat: 32.22484165
eave_height_m: 6.1
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000250.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000250.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000250
sculpt: sculpt.py
anchor:
  lon: -110.98780762
  lat: 32.22484165
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f6227fd536bf5bc0b1bf91e5c91c4040b3a0e69a38bf5bc0dae21a9fc91c4040d7ec928238bf5bc08ec1d4e0c71c40407d2bc88539bf5bc0a6d590b8c71c4040547e086039bf5bc0fa69920ec51c4040ba21d79736bf5bc04ef2237ec51c4040f6227fd536bf5bc0b1bf91e5c91c4040
  bbox:
  - -110.9878859
  - 32.2247637
  - -110.9877071
  - 32.2249114
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000250 — Schwalen--Gomez House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text Section 7 + Photos viewed. Schwalen/Gomez Home Place: adobe farmhouse enlarged 1911 to stuccoed two-story Bungalow-influenced house, second story projecting over segmented-arched front porch, normal-pitch gable roof with dormers north and south, unenclosed covered rear porch, double-hung wood windows, composition shingles.

## Match decision

score 38.8 dist 1.2m area 205.3m2, margin 8.3; east front to Melwood Ave. Chosen GERS `db242b74-e3d1-45a6-bede-69db9c725feb` v2, score 38.8, dist 1.2 m,
area 205.3 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = footprint ring vertex-mean
(-110.98780762, 32.22484165), never the NRHP point (-110.98770047799997, 32.224829517000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16×15 m modelled block on footprint axes
   (u at -90°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/parapets, porches, chimneys and defining features as documented;
   lettering not modelled (blank sign bands where documented).

Palette wall [0.86, 0.8, 0.68, 1] / roof [0.38, 0.34, 0.3, 1] / dark-glass accent [0.08, 0.11, 0.14, 1], texture stucco.
Heights eave 6.1 m / total 8.8 m — Eave 6.1m/total 8.8m: two stories + gable, photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient (or, where text not digitized, photos).

## Judge reviews

# Judge — 92000250 Schwalen--Gomez House

Scores: 4/3.5/3.5/4/3.5 = 3.70
Verdict: PASS
Largest discrepancy: segmented-arched front porch openings are filled dark, reading as black arches rather than an open porch under the projecting second story
footprintProblem: none

## Critique
Two-story stuccoed house, gable roof with north/south dormers, upper story over front porch, rear covered porch and double-hung rhythm match Section 7/photo (front gable, three arches). Dormers and rear porch are legible; porch columns/arches present but dark fill overstates solidity. Palette stucco/shingle in sculpt.py.

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front + opposite renders of candidate.gltf compared with nomination Section 7/photos in cache-az7-4 and README match notes. Renderer ignores wall texture color, so palette scored from sculpt.py/README; painter-sort bowtie shards distinguished from geometry as noted.

## Regression / detail check
Regression/detail: dormers documented, cross-gable intact, porch attached; bowties painter-sort. No unevidenced chimney/signage; openings regular, glass dark.
