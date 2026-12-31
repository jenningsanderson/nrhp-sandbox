---
nrhp_ref: '85000331'
name: Denver and Rio Grande Western Railway Depot
state: new-mexico
county: san_juan
city: Aztec
address: 314 Rio Grande
gers_id: 5a943929-b690-4c3c-ab32-da2027549d89
overture_version: 4
status: finished
held_reason: null
lon: -107.99015925
lat: 36.8239928
eave_height_m: 3.7
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000331.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000331.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000331
sculpt: sculpt.py
anchor:
  lon: -107.99015925
  lat: 36.8239928
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fec753a060ff5ac093c1f63878694240e891f58a5dff5ac01df3f054766942407d827ae95cff5ac0216239f87869424093b8d8fe5fff5ac097303fdc7a694240fec753a060ff5ac093c1f63878694240
  bbox:
  - -107.9902726
  - 36.8239237
  - -107.9900459
  - 36.8240619
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000331 — Denver and Rio Grande Western Railway Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (track side 3/4). D&RGW Depot 314 Rio Grande built 1915, concrete foundation, tongue-and-groove siding to continuous sill, shiplap above, large enclosed eaves above lintels, stickwork in gable, window bay, concrete passenger pad. Photo: long one-story hip/gable roof, projecting bay right, chimney, broad eaves.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `5a943929-b690-4c3c-ab32-da2027549d89` v4, score 36.9, dist 3.1 m,
area 177.4 m², sources Microsoft ML Buildings.
Score 36.9 (>=34), 177m2 ML footprint 3.1m from point, 18.0x9.6m long depot plan parallel to former track/Rio Grande. Anchor unverified.
Anchor = footprint ring vertex-mean (-107.99015925, 36.8239928), never the NRHP point
(-107.99016407499994, 36.82407293500006).

## Model / stages / palette / heights

1. Massing: long one-story depot block, hipped roof with gablet, bay projection.
2. Openings/features: continuous-sill window rhythm track side, doors, bay windows.
3. Refinement: two-tone siding band at sill, stickwork gable band, pad, chimney.

Heights eave 3.7 m / total 5.6 m: One story + broad-eaved roof from Section 7/photo.
Gaps/inference: Track-side front inferred NE; freight door placement inferred.

## Judge reviews

# Independent judge — 85000331 Denver and Rio Grande Western Railway Depot (san_juan, New Mexico)

Judge did not sculpt this model. Compared candidate render (`85000331-render.png`, 4 azimuths; stage-2 render `85000331-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: Two-tone siding band at sill is too dark/thick; freight-end treatment inferred
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Long one-story depot plan, broad eaves, projecting bay/gablet and continuous-sill window rhythm match photo and Section 7. Roof is a shallow hip rather than the photo's stronger hip/gable combination.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: stickwork gable, tongue-and-groove/shiplap split and concrete pad present but crude; chimney small. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.
