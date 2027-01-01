---
nrhp_ref: 100000952
name: Farmers State Bank of Cope
state: colorado
county: washington
city: Cope
address: 45450 Washington Ave.
gers_id: d112c4ab-6ebd-492d-a4e5-e06f2ac1e5f9
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -102.85116952000001
lat: 39.6636199
eave_height_m: 4.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000952.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000952.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000952
sculpt: sculpt.py
anchor:
  lon: -102.85116952000001
  lat: 39.6636199
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000931d1b8178b659c0d70d805df2d443401af8510d7bb659c0b4efe599f2d44340f7aba5257bb659c0f6a22c32f0d443406fd16e9978b659c08501f0f4efd44340931d1b8178b659c0d70d805df2d44340
  bbox:
  - -102.8512663
  - 39.6635729
  - -102.851105
  - 39.6636536
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100000952 — Farmers State Bank of Cope

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text-only (photos not digitized))

1918 1-story poured-concrete bank approx 27.5x36.5ft corner entrance, flat sloping roof parapet E/S/N stepped, concrete stringcourse, large fixed east window, indented sign panel. Photos not digitized (PNG).

## Match decision

Chosen GERS `d112c4ab-6ebd-492d-a4e5-e06f2ac1e5f9` v1, candidate #0, score 34.0, dist 6.0 m,
area 109.2 m², name None, sources ['OpenStreetMap'], evidence ['dist 6.0m'].
Footprint problem: none.
Anchor = footprint ring vertex-mean (-102.85116952000001, 39.6636199), never the NRHP point [-102.85128095799996, 39.66352735100003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.1×8.4 m block on footprint axes (u at 176.6°,
   front at +v), flat roof, eave 4.6 m / total 5.4 m.
2. Openings/features: 2 front bays, 1 floor(s), rect windows, central door;
   features: steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.78, 0.75, 0.7, 1] roof [0.45, 0.43, 0.4, 1],
   texture concrete. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 100000952 Farmers State Bank of Cope

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text-only (photos not digitized); candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3.5, openings/bays 3, features 3, materials/color 3.5, footprint fit 4 (mean 3.40)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: corner entrance, stepped parapet and indented sign panel only weakly suggested; massing/dims and large window match text
footprintProblem: none
