---
nrhp_ref: '85003640'
name: Slaughter--Hill Ranch
state: new-mexico
county: chaves
city: Roswell
address: 1601 E. Second St.
gers_id: 47416b0f-282d-4df1-8e1f-393d7ea1ca41
overture_version: 4
status: finished
held_reason: null
lon: -104.4969151
lat: 33.397992275
eave_height_m: 3.4
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003640.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003640.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003640
sculpt: sculpt.py
anchor:
  lon: -104.4969151
  lat: 33.397992275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d9a89894cc1f5ac07e1ea33cf3b24040ea0d524bce1f5ac0cb170f4af3b24040e4086355ce1f5ac03eb14e95efb24040d3a3a99ecc1f5ac08577b988efb24040d9a89894cc1f5ac07e1ea33cf3b24040
  bbox:
  - -104.4969686
  - 33.397935
  - -104.4968616
  - 33.3980496
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003640 — Slaughter--Hill Ranch

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (south elevation). Slaughter-Hill Ranch single-room homestead 1.5 stories hand-hewn horizontal logs dovetail joints, stone foundation, side-gabled wood shingle roof, viga/board ceiling loft reached through opening high on east elevation, single door south facade — only openings. Photo: log gable end, loft opening, later plastered building east close (not modelled).

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `47416b0f-282d-4df1-8e1f-393d7ea1ca41` v4, score 38.8, dist 1.2 m,
area 120.8 m², sources Microsoft ML Buildings.
Score 38.8 (>=34), 121m2 ML footprint 1.2m from point, 12.5x9.7m converging with log homestead. Anchor unverified.
Anchor = footprint ring vertex-mean (-104.4969151, 33.397992275), never the NRHP point
(-104.49685049499999, 33.39799487000005).

## Model / stages / palette / heights

1. Massing: log rectangle, side-gabled shingle roof ridge E-W.
2. Openings/features: only documented openings: south door, high east loft opening.
3. Refinement: log course bands, stone foundation band, dovetail corner posts.

Heights eave 3.4 m / total 5.9 m: 1.5 stories side-gable from Section 7/photo.
Gaps/inference: No windows modelled per nomination (only openings stated).

## Judge reviews

# Independent judge — 85003640 Slaughter--Hill Ranch (chaves, New Mexico)

Judge did not sculpt this model. Compared candidate render (`85003640-render.png`, 4 azimuths; stage-2 render `85003640-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 4/4/3.5/3.5/3.5 = 3.70
Verdict: PASS
Largest discrepancy: Log texture is banding only; dovetail joints not modelled
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Single-room 1.5-story hand-hewn log homestead, side-gabled shingle roof and — correctly — only the documented openings (south door, high east loft opening) match Section 7 and photo. Strongest Chaves model; remaining weakness is material realism and pale foundation band.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: horizontal log courses present; stone foundation and viga/board ceiling not visible externally. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.
