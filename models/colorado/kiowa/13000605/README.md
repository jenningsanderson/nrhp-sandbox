---
nrhp_ref: 13000605
name: Crow--Hightower House
state: colorado
county: kiowa
city: Eads
address: 909 Maine St.
gers_id: 5f12f98d-e9c8-4d03-b91e-c2c6ab6caf6d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -102.7814812
lat: 38.4831158
eave_height_m: 3.4
total_height_m: 3.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000605.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000605.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000605
sculpt: sculpt.py
anchor:
  lon: -102.7814812
  lat: 38.4831158
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000632992af04b259c093399677d53d43402288f37002b259c093399677d53d43402288f37002b259c0852348a5d83d4340632992af04b259c0852348a5d83d4340632992af04b259c093399677d53d4340
  bbox:
  - -102.781536
  - 38.483077
  - -102.781399
  - 38.483174
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000605 — Crow--Hightower House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; none; circular plan in rectangular footprint. No judge scores claimed; awaiting independent judge.

## Evidence (text-only (photos not digitized))

1-story circular 40ft-diameter blond wire-cut brick house red trim, flat roof slight rear slope, crenellated parapet red projecting bricks, SW semicircular turret conical wood-shingle roof, diamond-pane door. Photos not digitized.

## Match decision

Chosen GERS `5f12f98d-e9c8-4d03-b91e-c2c6ab6caf6d` v2, candidate #0, score 35.3, dist 4.7 m,
area 128.7 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 4.7m'].
Footprint problem: none; circular plan in rectangular footprint.
Anchor = footprint ring vertex-mean (-102.7814812, 38.4831158), never the NRHP point [-102.78143680799997, 38.48321616700008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.2×12.2 m block on footprint axes (u at 0.0°,
   front at +v), flat roof, eave 3.4 m / total 3.9 m.
2. Openings/features: 5 front bays, 1 floor(s), rect windows, central door;
   features: turret,steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.8, 0.68, 0.5, 1] roof [0.45, 0.35, 0.28, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 13000605 Crow--Hightower House

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text-only (photos not digitized); candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3.5, openings/bays 3, features 3.5, materials/color 3, footprint fit 3.5 (mean 3.30)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: flat roof with crenellated red-brick parapet replaced by dominant brown pyramidal roof; circular plan/turret present but red trim weak
footprintProblem: none
