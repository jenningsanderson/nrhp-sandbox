---
nrhp_ref: '82000187'
name: Chinese Odd Fellows Building
state: idaho
county: ada
city: Boise
address: 610-612 Front St.
gers_id: fb48189d-3c54-457d-bede-2ad0f5fd2cfa
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.202922925
lat: 43.6133354
eave_height_m: 7.5
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000187.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000187.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000187
sculpt: sculpt.py
anchor:
  lon: -116.202922925
  lat: 43.6133354
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000963e7441fd0c5dc0ba9e8d017ece4540b0e8d66bfa0c5dc0ce6c57e883ce454043e7902ffc0c5dc01b608b8285ce4540486de2e4fe0c5dc0a78988ac7fce4540963e7441fd0c5dc0ba9e8d017ece4540
  bbox:
  - -116.2030575
  - 43.6132204
  - -116.2027845
  - 43.6134494
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000187 — Chinese Odd Fellows Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"very simple two-story brick commercial building facing south on Front Street, thirty-by-sixty-foot rectangular plan, shop below and lodge hall above, three double-hung sash windows in second-story facade with segmentally arched heads of triple header rows, complex corbel table of outset brick above, plain low parapet with header coping (photo from south)"

## Match decision

Chosen fb48189d width 10.3 m converges with documented 30 ft (9.1 m) facade; its 24.4 m depth exceeds documented 60 ft (18.3 m), so documented depth inset from the Front Street face with demoted plinth behind. Point-in bc4d62bf rejected as merged outline 38 m wide conflating rear/neighbouring mass.
Chosen GERS fb48189d-3c54-457d-bede-2ad0f5fd2cfa v1 score 36.0 dist 4.0 m
area 240.9 m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean (-116.202922925, 43.6133354), never the NRHP point
(-116.20300934999995, 43.613387912000064).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination; documented size
   inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat
   sash, dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled.

Heights eave 7.5 m / total 8.2 m from documented dimensions
where given and photo proportion. Wall [0.8, 0.76, 0.68, 1], roof [0.36, 0.33, 0.3, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor
left white/absent so the texture carries the colour.
Gaps: Storefront disposition altered in nomination; modelled as shopfront doors/windows from photo.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/4/3/2/2 = 3.0
Verdict: HELD
Largest discrepancy: chosen outline depth exceeds the documented 60 ft, leaving a rear plinth, and brickwork renders pale beige
footprintProblem: too-big
Three segmental-arched upper windows, corbel-table band, parapet and shopfront match the 30 ft facade (merged 38 m point-in outline correctly rejected), but documented-depth inset on an over-deep footprint and washed-out brick colour hold it.
Fix round (stage-5): brick colour corrected from pale beige [0.80,0.76,0.68] to red brick [0.54,0.29,0.21] (wall baseColorFactor still absent/textured); documented 30x60 ft block kept, rear plinth quieted (0.12 m, inset, strictly inside outline). Scores/verdict unchanged; awaiting re-judge.

## Re-judge (stage-5)
Final scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: over-deep chosen outline still leaves a rear plinth slab behind the documented 30x60 ft block
footprintProblem: too-big
Brick colour fix verified: rendered walls are red brick (texture mean [0.52,0.27,0.20], wall factor absent), replacing the pale beige. Three upper facade windows, corbel band, parapet and shopfront match the Front Street photo, though segmental arches barely read and side lower walls are blank with invented upper windows. The quieted rear plinth still covers the over-deep merged outline in plan/iso, capping footprint fit.
