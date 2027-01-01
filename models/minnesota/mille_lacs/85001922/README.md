---
nrhp_ref: '85001922'
name: Dunn, Robert C., House
state: minnesota
county: mille_lacs
city: Princeton
address: 708 S. 4th St.
gers_id: 6dd27e64-26b5-4b08-9a72-318ab08b9122
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest 12.5m'
lon: -93.58433624
lat: 45.56608425
eave_height_m: 7.1
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001922.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001922.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001922
sculpt: sculpt.py
anchor:
  lon: -93.58433624
  lat: 45.56608425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000c6713b8f656557c0f2c92f2878c8464030f14751676557c00a0cfe2378c84640e913d44b676557c03683ae3374c8464066c28aae666557c05f025c3574c846403d43ddac666557c0dd0fd31973c84640d2c3d0ea646557c05a8ddb1e73c84640fc427eec646557c0dc7f643a74c8464008ac1c5a646557c0713f3b3b74c84640bbc9b95e646557c0f816d68d77c8464031b2648e656557c03ad8518b77c84640c6713b8f656557c0f2c92f2878c84640
  bbox:
  - -93.584431
  - 45.5660126
  - -93.58425
  - 45.5661669
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest 12.5m'
  sculptor_agent: 8a58406f-a952-4956-aad7-9a4c698c1702
  judge_agent: 2eeef833-0435-4a34-a467-b2456adb43f6 (JUDGE.md complete before error)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001922 — Dunn, Robert C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Colonial Revival brick house facing south, 2 stories+basement+attic, balustraded porch fluted Roman Doric columns on brick piers dentilled entablature full front + front third east, hipped roof three large pedimented gables south/east/west, bracketed eaves past two symmetrical front bays + wider east bay, Palladian window front gable, tall chimneys east/west, etched/colored glass. Photo looking northwest viewed. Carriage house/garage separate, not modelled.

## Match decision

Chosen GERS `6dd27e64-26b5-4b08-9a72-318ab08b9122` v4, score 27.5, dist 12.5 m,
area 206.9 m², sources ['Microsoft ML Buildings']. Nearest 6dd27e64 score27.5 dist12.5m area206.9m2 bbox14.1x17.1m assumptive <=25m identity_held; size/form converge, porch projection in outline south.
Anchor = footprint ring vertex-mean (-93.58433624, 45.56608425), never the NRHP point [-93.58437854399995, 45.56590006000005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.1×17.1 m extent on footprint axes (u at 0.0°), roof/tower massing per nomination (subset rects where footprint is merged, see sculpt.py).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/plaques as documented; lettering not modelled.

Heights eave 7.1 m / total 10.6 m from nomination form and photo
proportion. Wall [0.52, 0.3, 0.24, 1], roof [0.3, 0.28, 0.28, 1], accent [0.88, 0.85, 0.78, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 85001922

Scores: 3/3/2/3/3 = 2.8
Verdict: HELD
Largest discrepancy: one tall chimney renders floating detached from the roof
footprintProblem: none

Independent judge (separate from sculptor), cache-mn11: nomination Section 7 text and Photos viewed in cache, candidate render viewed, README/sculpt.py checked for features/footprint. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Two-storey brick Colonial Revival block, hipped roof with south/east pedimented gables, Palladian gable window, full-front/wrap porch on piers with rail, bracketed eaves and regular symmetrical bays match the photo. The detached floating chimney is a major geometry defect; fluted Doric detail, dentils and etched glass are simplified. Regression/detail: windows regular, porch columns/piers present, gable silhouette correct; fix chimney seating before any added detail.
