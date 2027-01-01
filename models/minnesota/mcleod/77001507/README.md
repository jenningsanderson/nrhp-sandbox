---
nrhp_ref: '77001507'
name: Hutchinson Carnegie Library
state: minnesota
county: mcleod
city: Hutchinson
address: Main St.
gers_id: de2f0e49-bae7-4083-8d6b-ea3f7e601903
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held: reassigned larger footprint, assumptive'
lon: -94.37296722
lat: 44.88861562
eave_height_m: 6.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001507.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001507.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001507
sculpt: sculpt.py
anchor:
  lon: -94.37296722
  lat: 44.88861562
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000000338408dd9757c09aaecc00bc7146409509641bdd9757c0507a956bc0714640526a8a5be09757c021c8e64fc0714640f2333f48e09757c0d53c47e4bb71464000338408dd9757c09aaecc00bc714640
  bbox:
  - -94.3730687
  - 44.8885465
  - -94.3728658
  - 44.8886847
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held: reassigned larger footprint, assumptive'
  sculptor_agent: 8a58406f-a952-4956-aad7-9a4c698c1702
  judge_agent: 2eeef833-0435-4a34-a467-b2456adb43f6 (JUDGE.md complete before error)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77001507 — Hutchinson Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1904 Neo-Classical Carnegie library: one story on high basement, rectangular buff brick+limestone, five-bay front, combination gable/hip asphalt roof crested ridges, full pediment over recessed entry, Roman Doric columns, corner pilasters, limestone sill course/lintels, full entablature. Photos viewed (rear/west: tall windows, chimney, basement windows).

## Match decision

Chosen GERS `de2f0e49-bae7-4083-8d6b-ea3f7e601903` v4, score 28.3, dist 11.7 m,
area 234.8 m², sources ['Microsoft ML Buildings']. REJECT point-in 35ff1891 (78.1m2, 9.9x8.2m - too small for five-bay library, likely square structure); choose de2f0e49 score28.3 dist11.7m area234.8m2 15.7x14.9m by size/form convergence, assumptive <=25m identity_held.
Anchor = footprint ring vertex-mean (-94.37296722, 44.88861562), never the NRHP point [-94.37293585499998, 44.888789229000054].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.7×14.9 m extent on footprint axes (u at 1.4°), roof/tower massing per nomination (subset rects where footprint is merged, see sculpt.py).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/plaques as documented; lettering not modelled.

Heights eave 6.4 m / total 8.8 m from nomination form and photo
proportion. Wall [0.76, 0.68, 0.52, 1], roof [0.32, 0.3, 0.3, 1], accent [0.25, 0.28, 0.32, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 77001507

Scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: assumptive footprint identity: point-in footprint was rejected as too small and the chosen 234.8 m2 footprint is not verified as the five-bay library
footprintProblem: unsure-match

Independent judge (separate from sculptor), cache-mn11: nomination Section 7 text and Photos viewed in cache, candidate render viewed, README/sculpt.py checked for features/footprint. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Hip-roofed one-storey-on-basement massing, entry pediment/columns, entablature/sill bands and tall regular windows read as the Neo-Classical Carnegie library; buff-brick palette is right. Combination gable/hip crested roof is simplified to a plain hip, corner pilasters are weak, and the render does not verify the recessed five-bay front. Regression/detail: windows stay regular, chimney present, no statue/spire confusion; cresting and limestone lintels are missing detail.
