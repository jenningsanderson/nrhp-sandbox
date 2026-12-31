---
nrhp_ref: 15000668
name: Bristol Town Hall
state: new-hampshire
county: grafton
city: Bristol
address: 45 Summer St.
gers_id: 54bbeebf-3623-4f07-a812-8f5088704dea
overture_version: 2
status: finished
held_reason: null
lon: -71.7355532
lat: 43.592385449999995
eave_height_m: 5.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000668.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000668.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000668
sculpt: sculpt.py
anchor:
  lon: -71.7355532
  lat: 43.592385449999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000738ef0ac13ef51c03b2e4f8cd1cb4540d8fad81313ef51c06ce6351bd0cb4540871ff70810ef51c0c453d9c1d2cb4540cd21a98512ef51c0b5d5f6c0d8cb4540e92b483316ef51c0456e3c8ed5cb45403dbdad4f14ef51c08f7461ffd0cb4540738ef0ac13ef51c03b2e4f8cd1cb4540
  bbox:
  - -71.73573
  - 43.5922884
  - -71.7353537
  - 43.5925523
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 5c6eafea-0f98-45cc-bfd3-f21c0d792ffb
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000668 — Bristol Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence

1849 Greek Revival 1.5-story timber town hall: main block 45x74 ft, 3x5 bays, pedimented front gable, recessed entrance porch 14x5 ft with double doors, paired narrow 1/1 flanking, two 2/2 gable windows, east five 6/6, steep standing-seam metal roof, boxed cornices, paneled corner/porch pilasters, entablature, 3 slender brick chimneys, 2 ridge ventilators; west shed-roof wing 12 ft wide, six 6/6 on west, front door, brick vault at rear with flat concrete roof. Text + floor plan viewed; Photos PDF placeholder only.

## Match decision

Confident: 54bbeebf score 110.0, point-in-footprint, 476.9 m2, OSM name 'Old Town Hall'; outline = main+wing+vault.
Chosen GERS `54bbeebf-3623-4f07-a812-8f5088704dea` v2, score 110.0, dist 0.0 m,
area 476.9 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], name Old Town Hall.
Anchor = footprint ring vertex-mean (-71.7355532, 43.592385449999995), never the NRHP point
(-71.73548160999997, 43.592361450000055).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 31°),
   roof/tower massing per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, clocks/crosses
   as documented; lettering not modelled.

Heights eave 5.6 m / total 10.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm.

## Judge reviews

# Judge review — 15000668 Bristol Town Hall
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 4/4/3/4/4 = 3.8
Verdict: PASS
Largest discrepancy: Recessed entrance porch is only a lip/deck, not a recess; carve the 14x5ft porch into the facade.
footprintProblem: none
Main block, west shed wing and rear brick vault follow the named outline and documented plan.
Three-bay front, paired narrow sash, gable windows, five east and six wing windows are correctly counted.
Three chimneys and two ridge ventilators are present; pilasters/entablature read well.
White clapboard, metal roof and brick vault materials are appropriate; footprint fit is good.
