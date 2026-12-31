---
nrhp_ref: 80000899
name: St. Mark United Presbyterian Church
state: colorado
county: elbert
city: Elbert
address: 225 Main St.
gers_id: a811492e-afee-44b5-8966-9a80378a5051
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.537738475
lat: 39.22053495
eave_height_m: 4.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000899.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000899.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000899
sculpt: sculpt.py
anchor:
  lon: -104.537738475
  lat: 39.22053495
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000d5511f926b225ac08d599b6b3d9c4340702dee9a6b225ac04f3a36a7379c4340e23323cd69225ac0a83d80a0379c43400c885ae468225ac0553f259d379c4340596abddf68225ac09b9dfb613a9c43401730dc146a225ac0835b2d663a9c43409ab2d30f6a225ac07b1cbc653d9c4340d5511f926b225ac08d599b6b3d9c4340
  bbox:
  - -104.5378177
  - 39.2204472
  - -104.537651
  - 39.2206244
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000899 — St. Mark United Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; assumptive nearest 15.1m; footprint larger than nave+tower. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1.5-story clapboard church wood foundation, high gable roof, straddle-ridge brick chimney, projecting east tower/spire with 4-sided cupola forming narthex, stained-glass lancets. Photo1 viewed: white church steep spire.

## Match decision

Chosen GERS `a811492e-afee-44b5-8966-9a80378a5051` v2, candidate #0, score 24.9, dist 15.1 m,
area 214.8 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 15.1m'].
Footprint problem: assumptive nearest 15.1m; footprint larger than nave+tower.
Anchor = footprint ring vertex-mean (-104.537738475, 39.22053495), never the NRHP point [-104.53773883499997, 39.22031132500007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18×10 m block on footprint axes (u at 16.1°,
   front at +v), gable roof, eave 4.6 m / total 8.8 m.
2. Openings/features: 3 front bays, 1 floor(s), gothic windows, central door;
   features: spire,steps,chimney.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.92, 0.9, 0.85, 1] roof [0.25, 0.23, 0.22, 1],
   texture wood. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 80000899 St. Mark United Presbyterian Church

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3, openings/bays 2.5, features 2, materials/color 3.5, footprint fit 2.5 (mean 2.70)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: projecting tower is a boxy shaft with shallow cap, not the open belfry with steep spire in photo; lancets sparse and footprint larger than nave+tower
footprintProblem: too-big
