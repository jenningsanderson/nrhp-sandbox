---
nrhp_ref: 85000086
name: Boggs Lumber and Hardware Building
state: colorado
county: yuma
city: Eckley
address: 125 N. Main St.
gers_id: 2295b68a-ff4c-437a-b910-b4a39af19439
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -102.48912160769231
lat: 40.11328356153846
eave_height_m: 7.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000086.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000086.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000086
sculpt: sculpt.py
anchor:
  lon: -102.48912160769231
  lat: 40.11328356153846
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e5e088a44c9f59c01e92109b7e0e4440f16030244c9f59c0b351e79b7e0e4440508072254c9f59c05223997a820e4440a79f26e9509f59c0ff243e77820e444012e04fe8509f59c012de1e84800e4440318fa1084e9f59c03b5dcc85800e4440672f36084e9f59c0b984e8b57e0e44407fd0c4854d9f59c0b984e8b57e0e4440493030864d9f59c024bfd941800e4440d85d45eb4d9f59c024bfd941800e4440a3bdb0eb4d9f59c0acd0f69e800e44407aa05fa54c9f59c04190cd9f800e4440e5e088a44c9f59c01e92109b7e0e4440
  bbox:
  - -102.4893134
  - 40.1132387
  - -102.4890223
  - 40.1133569
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000086 — Boggs Lumber and Hardware Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; assumptive nearest 10.2m. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

2-story rectangular brick lumber/hardware flat roof, symmetrical west facade central recessed entrance large display windows, segmental-arch 1/1 sash stone sills, belt course diaper band corbelling. Photo1 viewed (display window).

## Match decision

Chosen GERS `2295b68a-ff4c-437a-b910-b4a39af19439` v4, candidate #0, score 29.8, dist 10.2 m,
area 193.1 m², name None, sources ['Microsoft ML Buildings'], evidence ['dist 10.2m'].
Footprint problem: assumptive nearest 10.2m.
Anchor = footprint ring vertex-mean (-102.48912160769231, 40.11328356153846), never the NRHP point [-102.48890288299998, 40.11332387600004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.3×14.8 m block on footprint axes (u at 165.1°,
   front at +v), flat roof, eave 7.4 m / total 8.2 m.
2. Openings/features: 3 front bays, 2 floor(s), arch windows, central door;
   features: canopy.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.55, 0.3, 0.23, 1] roof [0.4, 0.38, 0.36, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 85000086 Boggs Lumber and Hardware Building

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3.5, openings/bays 2.5, features 2.5, materials/color 3.5, footprint fit 3 (mean 3.00)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: symmetrical west facade with central recessed entrance and large display windows absent; small arch windows and side canopy instead
footprintProblem: none
