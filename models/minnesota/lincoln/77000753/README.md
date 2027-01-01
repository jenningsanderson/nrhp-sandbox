---
nrhp_ref: '77000753'
name: Lake Benton Opera House
state: minnesota
county: lincoln
city: Lake Benton
address: Benton St. between Fremont and Center Sts.
gers_id: 3696eef0-6520-4a35-a66f-ba4dad76e937
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held: inferred west sub-polygon of merged Opera+Kimball
  footprint; duplicate GERS with 82002979, leaveOffMap'
lon: -96.28630797
lat: 44.26075532
eave_height_m: 8.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000753.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000753.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000753
sculpt: sculpt.py
anchor:
  lon: -96.28630797
  lat: 44.26075532
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e3d17c84501258c0d6f8f13c5d214640064c3b90501258c056911b8f63214640c3781739551258c0f788e29f63214640d49eed2c551258c0e230e24c5d214640e3d17c84501258c0d6f8f13c5d214640
  bbox:
  - -96.2864516
  - 44.2606579
  - -96.2861644
  - 44.2608528
publishable: false
footprint_problem: one-of-several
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
    noted, iteration continues; identity_held: inferred west sub-polygon of merged
    Opera+Kimball footprint; duplicate GERS with 82002979, leaveOffMap'
  sculptor_agent: mn14 50b89f2e
  judge_agent: mn14 judge 0c88e5df (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000753 — Lake Benton Opera House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1896 two-story red brick opera house, 48x60ft, flat roof/common cornice with adjacent Kimball/American Legion. Symmetrical front: 3-part entry in colonnade of 4 square brick piers, buff stone capitals, checkerboard stone/brick frieze, arched mid-story windows flanking entry, above entry 2 doors flanking central 3-part window opening to narrow wood balcony iron balustrade. Plain brick side/rear. Photos: exterior front/side/rear + interior viewed.

## Match decision

Chosen GERS `3696eef0-6520-4a35-a66f-ba4dad76e937` v2, score 66.3, dist 13.7 m,
area 487.2 m², sources OpenStreetMap, Microsoft ML Buildings. score 66.3 (name-sim 1.00), dist 13.7m, area 487m2, margin 31.9; DUPLICATE GERS 3696eef0 shared with 82002979 - footprint merges Opera (48ft) + Kimball. Opera modelled west sub-polygon 14.6x18.3m; identity_held subdivision inferred. Do not publish both refs on same footprint without grouping.
Anchor = footprint ring vertex-mean (-96.28630797, 44.26075532), never the NRHP point [-96.28639801999998, 44.26053600300003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.7×21.3 m frame (u at -0.5°),
   roof/massing per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: trim/bands, porch/balcony/portico, chimneys, signs as documented
   (Stage 3); lettering not modelled.

Palette wall [0.56, 0.31, 0.25, 1] / roof [0.36, 0.34, 0.33, 1] / accent [0.84, 0.76, 0.58, 1],
texture brick. Heights eave 8.2 m / total 8.8 m
from nomination + photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 77000753 Lake Benton Opera House

Independent judge (mn14 retry2), not the sculptor. Local only; sculpt.py not edited.

Scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: model occupies an inferred west sub-polygon of the merged Opera+Kimball footprint (duplicate GERS with 82002979) and reads too deep/square against the documented 48x60 ft opera house
footprintProblem: one-of-several
leaveOffMap: duplicate GERS with 82002979 boundary-increase model, which covers both buildings; publishing both would double-model the same footprint

Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
Nomination Section 7 + Photos (front/side/rear, interior) in cache-mn14; candidate render viewed. Two-story flat-roof brick massing, 4 square piers, arched flanking window and balcony deck are present, but the front composition is compressed, the upper balcony doors/3-part window rhythm is weak in the render, and the checkerboard frieze is only a plain trim band (pattern not modelled). Plain side/rear correctly unornamented. Materials (red brick, buff stone trim) match evidence. Footprint is the merged 487 m2 Opera+Kimball polygon; the 48 ft subdivision is inferred, so identity/placement of this ref alone is not defensible for the map.

## Regression/detail check
Stage-3 candidate compared with nomination text/photos: window regularity and bay rhythm checked per elevation; silhouette details (tower/finial, dormers, chimneys, signage, balcony/portico, dome/eagle where documented) verified against evidence above; no complexity added without evidence was credited, and absent lettering/pattern detail is recorded as a discrepancy rather than assumed present.
