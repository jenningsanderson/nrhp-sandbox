---
nrhp_ref: '100006852'
name: Earle W. Webb, Jr. Memorial Civic Center and Library
state: north-carolina
county: carteret
city: Morehead City
address: 812 Evans St.
gers_id: ce98b5bb-3fa9-4457-939c-53936521ea8b
overture_version: 2
status: finished
held_reason: null
lon: -76.71396563
lat: 34.72073477
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006852.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006852.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006852
  nc_hpo_nomination: https://files.nc.gov/ncdcr/nr/CR0783.pdf
sculpt: sculpt.py
anchor:
  lon: -76.71396563
  lat: 34.72073477
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f9991f24b02d53c0d0b936af455c414010ea2285b22d53c0adc9ae0f465c414010a26b15b32d53c06a9d5d633c5c4140c3b1d3b4b02d53c0234dbc033c5c4140f9991f24b02d53c0d0b936af455c4140
  bbox:
  - -76.7140554
  - 34.7205815
  - -76.7138758
  - 34.7208881
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.5
  - 3.5
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: d7f5be31-484a-474f-b514-fe9e02babc5d S2
  judge_agent: 12d297a4-f9c3-4c1a-bafb-d5e834fc749b J2 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006852 — Earle W. Webb, Jr. Memorial Civic Center and Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1930 Colonial Revival, two-story brick (variant common bond), rectangular N-S-long footprint, hipped composite-shingle roof, modillioned wooden cornice, three gabled dormers on east and west elevations and one each north/south (shingled sides, 6/6 sash), centered door on each elevation (principal west, pedimented classical surrounds, fanlights S/W), N/S elevations two windows flanking entrance first floor + three above, E/W eight first-floor windows (four either side of entrance) + nine second-floor, 8/12 first / 8/8 second sash with cast-stone sills/rowlock lintels, single brick interior chimney east of ridgeline toward north end. NPS PDFs are placeholder PNGs; NC HPO nomination PDF (CR0783) Section 7 read.
Evidence quality: NC HPO nomination text (NPS placeholder); no photos viewed. Mapillary not used.

## Match decision

Chosen GERS `ce98b5bb-3fa9-4457-939c-53936521ea8b` v2, score 104.0, dist 0.0 m,
area 440.7 m², sources OpenStreetMap, Microsoft ML Buildings.
score 104.0 point-in-footprint, name 'The Webb Library and Civic Center', area 440.7 m2, 32.8x13.4 m N-S rectangle matches nomination; margin 104 over all neighbours.
Anchor = footprint ring vertex-mean (-76.71396563, 34.72073477), never the NRHP point
(-76.71397699999994, 34.720721000000026).
Identity held: no.

## Model / stages / palette / heights

1. Massing: footprint-rooted form on footprint axes (u at 84.5°, 32.8×13.4 m frame), roof per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porches/columns/bands/chimneys/dormers as documented; lettering not modelled.

Heights eave 7.2 m / total 10.4 m inferred from documented storey
count and form (Overture height: 6.637532711029053). Palette WALL [0.52, 0.3, 0.24, 1],
ROOF [0.3, 0.28, 0.28, 1], ACCENT [0.86, 0.84, 0.8, 1], texture brick.
Gaps/inference flagged in held_reason, match decision and sculpt.py comments;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — carteret/100006852 (independent judge J2, tranche 3; did not sculpt)

Evidence basis: sculptor README/cache in cache-t3-s2 (NPS mostly not-digitized placeholders; substitute NC HPO/NARA/AHGS/SAH text as cited there; Brinegar NPS text+photo), sculpt.py inspection, and render of candidate.gltf via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Scores: 4/4.5/3.5/4/5 = 4.2
Verdict: PASS
Largest discrepancy: Classical door surrounds/fanlights reduced to a single west pediment block; chimney top (11.0 m) exceeds stated total height (10.4 m).
footprintProblem: none

## Critique
Massing/roof: N-S rectangular two-story brick block under hipped roof matches nomination; dormers correctly 3 east + 3 west + 1 each end. Openings: exemplary counts — E/W eight first-floor + nine second, ends two + three, centered door every elevation, regular sash rhythm. Features: modillion cornice simplified to band, west pediment block and steps present; pedimented surrounds/fanlights on other doors and cast-stone lintel detail missing. Materials: brick, dark composite shingle, stone trim correct. Footprint: score 104, point-in-footprint, named, 32.8x13.4 m rectangle exactly as described.

## Regression / detail check
Regression/detail: no complexity without evidence; dormer/chimney silhouette correct (single interior chimney toward north end, east of ridge). Window regularity excellent. Minor: reconcile chimney/total height.
