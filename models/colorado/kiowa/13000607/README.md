---
nrhp_ref: 13000607
name: Eads School Gymnasium
state: colorado
county: kiowa
city: Eads
address: W. 10th & Slater Sts.
gers_id: 001177c9-3117-4e60-8d05-bd842cd06d5f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -102.78275306
lat: 38.48315546
eave_height_m: 6.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000607.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000607.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000607
sculpt: sculpt.py
anchor:
  lon: -102.78275306
  lat: 38.48315546
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ee5bad1317b259c07989fbd9d93d43400aab67f71ab259c0a80d98d1d93d434022ed35f31ab259c0d4ccff50d53d4340069e7b0f17b259c03a083a5ad53d4340ee5bad1317b259c07989fbd9d93d4340
  bbox:
  - -102.7828959
  - 38.4830724
  - -102.7826575
  - 38.4832108
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000607 — Eads School Gymnasium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; footprint partial vs central+side wings described. No judge scores claimed; awaiting independent judge.

## Evidence (text-only (photos not digitized))

1929 Mission Revival gym, 1-story double-height central side-gable wing parapeted gables, stepped 1-story flat wings E/W, yellow magnesium brick dark-brown elaboration, 5 bays piers, arched fanlight transoms paired multi-light windows, standing-seam metal roof. Photos not digitized.

## Match decision

Chosen GERS `001177c9-3117-4e60-8d05-bd842cd06d5f` v2, candidate #0, score 36.5, dist 3.5 m,
area 315.9 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 3.5m'].
Footprint problem: footprint partial vs central+side wings described.
Anchor = footprint ring vertex-mean (-102.78275306, 38.48315546), never the NRHP point [-102.78270314699995, 38.48304191500006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.7×15.2 m block on footprint axes (u at 0.3°,
   front at +v), gable roof, eave 6.8 m / total 9.0 m.
2. Openings/features: 5 front bays, 1 floor(s), arch windows, central door;
   features: steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.78, 0.62, 0.38, 1] roof [0.35, 0.42, 0.4, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 13000607 Eads School Gymnasium

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text-only (photos not digitized); candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3, openings/bays 3.5, features 2.5, materials/color 3, footprint fit 2 (mean 2.80)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: stepped 1-story flat side wings and parapeted Mission gables absent; footprint covers only part of central+side-wing composition
footprintProblem: too-small
