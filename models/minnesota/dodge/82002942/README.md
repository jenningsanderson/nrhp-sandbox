---
nrhp_ref: '82002942'
name: Kasson Municipal Building
state: minnesota
county: dodge
city: Kasson
address: 12 W. Main
gers_id: f4a0b1d6-ec4d-4ea5-a8d6-92abfb2d54b1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -92.75045085
lat: 44.02933058
eave_height_m: 6.2
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002942.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002942.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002942
sculpt: sculpt.py
anchor:
  lon: -92.75045085
  lat: 44.02933058
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000045df3884053057c0e4d1d73dc3034640317c444c093057c0efdbb529c30346406c21c841093057c0c2f3f7f7be0346408084bc79053057c0212a430bbf03464045df3884053057c0e4d1d73dc3034640
  bbox:
  - -92.7505675
  - 44.0292654
  - -92.7503342
  - 44.0293958
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002942 — Kasson Municipal Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1917 Purcell & Elmslie Prairie School municipal building: two-story rectangular brick 62x38 ft, basement exposed rear, about 37 ft grade-to-ridge gable roof, end gables above roofline with terra-cotta coping and hexagonal louver centered in each gable, windows in long low dormers, second-story end facades and rear facade, exposed-concrete banding/paneling, geometric woodwork front entry; photo shows south front sign band, large ground-floor windows/doors, dormer window row, chimney, flagpole.

## Match decision

Chosen GERS `f4a0b1d6-ec4d-4ea5-a8d6-92abfb2d54b1` v2, score 38.5, dist 1.5 m,
area 263.1 m², margin 28.6 over next candidate, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
evidence ['dist 1.5m']. Anchor = footprint ring vertex-mean
(-92.75045085, 44.02933058), never the NRHP point (-92.75049142499995, 44.029252986000074).
Identity confidence / flags: awaiting judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/signage band as documented; lettering not modelled.

Heights eave 6.2 m / total 11.3 m from nomination form and photo
proportion. Palette wall [0.55, 0.32, 0.24, 1], roof [0.32, 0.3, 0.3, 1], accent/trim [0.78, 0.7, 0.58, 1],
texture brick. Gaps/inference flagged in held_reason and Evidence;
unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 82002942

Scores: 4/3/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: long low dormer row is sunken into roof slope and end gables do not rise above roofline with terra-cotta coping as documented
footprintProblem: too-big

Section 7/photos: 1917 Purcell & Elmslie Prairie School, two-story brick 62x38ft, ~37ft to ridge, end gables above roofline with terra-cotta coping and hexagonal louver each gable, windows in long low dormers/second-story ends/rear, exposed-concrete banding/paneling, geometric front entry, sign band in photo. Model height 11.3m matches 37ft, gable massing, dormer window row, hex/disc louvers, sign/concrete bands, chimney and flagpole present, but dormer box sits low/sunken, end gables flush, entry woodwork absent, block width 14.2m vs documented 11.6m (footprint 263 vs ~219m2). Regression/detail: dormer windows regular, flagpole/chimney silhouettes present, lettering correctly not modelled.

Judge: independent mn19j, cache-mn19 evidence + candidate.gltf render (pipeline/render_gltf_png.py). Pass bar mean>=3.5, none<3, footprint>=3. No sculpt.py edits.
