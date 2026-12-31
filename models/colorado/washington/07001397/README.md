---
nrhp_ref: 07001397
name: Akron Gymnasium
state: colorado
county: washington
city: Akron
address: W. 4th St. & Custer Ave.
gers_id: 08230915-efaa-4cca-baeb-7d129b1b4db5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.2175974
lat: 40.16181307142857
eave_height_m: 8.8
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001397.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001397.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001397
sculpt: sculpt.py
anchor:
  lon: -103.2175974
  lat: 40.16181307142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000befe7ff7e9cd59c0b5503239b5144440f9ba0cffe9cd59c04227840eba14444000e6b56df3cd59c06b781fecb91444409baa7b64f3cd59c003da0c26b41444407c37cc86ebcd59c0c74b9242b4144440a5b67988ebcd59c0a3135333b5144440befe7ff7e9cd59c0b5503239b5144440
  bbox:
  - -103.2179827
  - 40.1617477
  - -103.2174052
  - 40.161928
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001397 — Akron Gymnasium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; none; demolished high school not modelled. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Red brick gym complex: 2-story classroom east, central gym domed concrete roof skylights, 2-story backstage west, 1-story garage/shop, other flat roofs, main east entrance setback. Photo1 viewed (side).

## Match decision

Chosen GERS `08230915-efaa-4cca-baeb-7d129b1b4db5` v4, candidate #0, score 90.0, dist 0.0 m,
area 933.5 m², name None, sources ['Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Footprint problem: none; demolished high school not modelled.
Anchor = footprint ring vertex-mean (-103.2175974, 40.16181307142857), never the NRHP point [-103.21758510999996, 40.16180663700004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 49.7×21.9 m block on footprint axes (u at 177.6°,
   front at +v), flat roof, eave 8.8 m / total 10.8 m.
2. Openings/features: 7 front bays, 2 floor(s), rect windows, central door;
   features: dome,steps,chimney.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.55, 0.28, 0.21, 1] roof [0.5, 0.48, 0.45, 1],
   texture brick/concrete. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 07001397 Akron Gymnasium

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3, openings/bays 3, features 2, materials/color 3.5, footprint fit 3.5 (mean 3.00)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: central domed gym roof with skylights and stepped classroom/backstage/garage heights absent; uniform flat-roof slab
footprintProblem: none
