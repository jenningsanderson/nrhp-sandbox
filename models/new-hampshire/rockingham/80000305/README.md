---
nrhp_ref: 80000305
name: Square Schoolhouse
state: new-hampshire
county: rockingham
city: Nottingham
address: SR 156 and Ledge Farm Rd.
gers_id: 9c027dc8-6e31-4025-bde0-22ec19a79fae
overture_version: 4
status: finished
held_reason: null
lon: -71.10912015
lat: 43.10327095
eave_height_m: 6.2
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000305.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000305.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000305
sculpt: sculpt.py
anchor:
  lon: -71.10912015
  lat: 43.10327095
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d816f950fdc651c04f0c2483378d45408b96f210fcc651c056e938c8358d4540fdb33055fac651c02bd4e473388d45404a343795fbc651c024f7cf2e3a8d4540d816f950fdc651c04f0c2483378d4540
  bbox:
  - -71.1092112
  - 43.1032038
  - -71.1090291
  - 43.1033381
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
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

# 80000305 — Square Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; identity assumptive (nearest <=25m; exact size convergence). No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

c.1850 two-story gable frame schoolhouse 28ft6 x 40ft7, gable facade to Square, three-bay facade centre door + attic window, three bays each side, rear two windows/floor, Greek Revival pilastered doorway with transom/shallow pediment, corner pilasters, wide frieze/cornice, 6/6 sash, granite slab foundation, asphalt roof. Photo 1 viewed.

## Match decision

Chosen 9c027dc8 v4 score16.8 dist23.2m area105.0, 12.5x8.5m vs nominated 12.37x8.69m (107.6m2) - exact size convergence at SR156/Ledge Farm corner; nearest candidate, assumptive flagged. Others >=112m rejected by distance.
Anchor = footprint ring vertex-mean (-71.1091201, 43.1032710), never the NRHP point
(-71.10886108599993, 43.10310854700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted main/secondary blocks and roof forms per nomination/photos (u at -43.7°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/vents as documented; lettering not modelled.

Eave 6.2m/total 9.1m two stories + steep gable from photo proportion; Overture height 5.05m is below eave, not used. Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80000305 Square Schoolhouse
Judge agent: 3934c402-ed37-4f85-840b-fc2da1bf8c3e
Final scores: 4/4/3/4/5 = 4.00
Verdict: PASS
Largest discrepancy: Add the east elevation's rear first-floor doorway documented in Section 7 and verify the small chimney against the photos.
footprintProblem: none
Gable-front two-story massing, steep roof and 28.5x40.6ft proportions match the nomination and both photos; footprint 12.5x8.5m is an exact size convergence.
Three-bay facade with centre door and attic window, three bays per side and two rear windows per floor are regular and correctly placed.
Corner pilasters, wide frieze and shallow door pediment are present, though simplified.
White clapboard, dark asphalt roof and granite-slab foundation band are correct.
