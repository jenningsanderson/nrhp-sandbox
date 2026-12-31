---
nrhp_ref: 83001138
name: Ashland Town Hall
state: new-hampshire
county: grafton
city: Ashland
address: 10 Highland St.
gers_id: 419972c3-05c9-4b06-8f3d-dda3aee4b6cf
overture_version: 2
status: finished
held_reason: null
lon: -71.63194405
lat: 43.696718325
eave_height_m: 6.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001138.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001138.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001138
sculpt: sculpt.py
anchor:
  lon: -71.63194405
  lat: 43.696718325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008f86f82c74e851c08fec003e2ed9454030f7240b73e851c0c07c0d1c2bd94540df4cf15d6fe851c05ad93ee42dd945403edcc47f70e851c094895b0531d945408f86f82c74e851c08fec003e2ed94540
  bbox:
  - -71.6320908
  - 43.6966281
  - -71.6317973
  - 43.6968085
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
  sculptor_agent: 495f6d67-e817-46f5-a782-c7e4816f3e9f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001138 — Ashland Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, text+photos)

1871 brick town hall, rectangular gable roof, three bays west gable facade facing Highland St, five bays long sides, tall arched 9/9 windows granite sills arched hood moulds keystones, central double door transom/semicircular window, two arched gable windows and 1871 stone, corbelled rake, brick chimney rear ridge, gabled entry porch. Photo 1 viewed.

## Match decision

Chosen 419972c3 v2 score48.6 dist16.4m area242.9 name Ashland Town Hall exact. Rejected 96803702 unnamed 0.7m - NRHP point duplicates St Mark's point; name convergence wins.
Identity: confident by name: Ashland Town Hall; nearer unnamed footprint is St Mark's point-error neighbour.
Anchor = footprint ring vertex-mean (-71.63194405, 43.696718325), never the NRHP point [-71.63214811699999, 43.69686908500006].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at 27.8°).
2. Openings/features: bay rhythm, doors, windows, dormers per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/veranda/steps, crosses/clocks as documented; lettering not modelled.

Heights eave 6.6 m / total 11.2 m from nomination form and photo proportion.
Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 83001138 Ashland Town Hall
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 4/4/4/4/4 = 4.0
Verdict: PASS
Largest discrepancy: Minor: 1871 date stone is a plain block; hood moulds/keystones are simplified.
footprintProblem: none
Rectangular brick gable town hall with three-bay west facade and five-bay sides matches photo.
Tall arched windows, central double door, semicircular transom and two gable windows are correct.
Gabled entry porch, corbelled rake band and rear-ridge chimney are present.
Exact-name footprint correctly wins over duplicated NRHP point neighbour.
