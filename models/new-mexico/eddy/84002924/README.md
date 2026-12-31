---
nrhp_ref: '84002924'
name: Gesler, Edward R., House
state: new-mexico
county: eddy
city: Artesia
address: 411 W. Missouri Ave.
gers_id: 4dfde34c-f94f-4976-983d-25ad4fae2549
overture_version: 4
status: finished
held_reason: null
lon: -104.40211930000001
lat: 32.837678475
eave_height_m: 4.0
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002924.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002924.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002924
sculpt: sculpt.py
anchor:
  lon: -104.40211930000001
  lat: 32.837678475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000046651e54bd195ac00def833d376b4040d69b0766bb195ac01ffe501f376b40404de60e51bb195ac05361c7da3a6b4040bdaf253fbd195ac0d611d1f93a6b404046651e54bd195ac00def833d376b4040
  bbox:
  - -104.4021807
  - 32.8376197
  - -104.4020579
  - 32.8377373
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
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

# 84002924 — Gesler, Edward R., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (looking southeast). Gesler House 1.5-story cross-gable artificial stone Queen Anne, shingled roof gables clapboard/fish-scale pent roof at gable base, two double-hung windows each gable, bay window west, porch inset NW corner rectangular plan, rock-face walls smooth lintels/sills belt course quarter height, painted yellow.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `4dfde34c-f94f-4976-983d-25ad4fae2549` v4, score 90.0, dist 0.0 m,
area 137.3 m², sources Microsoft ML Buildings.
Score 90.0 point-in-footprint, 137m2 ML trace at 411 W. Missouri south side front north. Anchor unverified (ML).
Anchor = footprint ring vertex-mean (-104.40211930000001, 32.837678475), never the NRHP point
(-104.40215984299999, 32.83769897800005).

## Model / stages / palette / heights

1. Massing: rectangular artificial-stone house cross-gable roof, NW inset porch.
2. Openings/features: gable paired windows, front door/windows, west bay.
3. Refinement: pent-roof bands, belt course, porch columns, chimney.

Heights eave 4.0 m / total 7.8 m: 1.5 stories cross-gable from Section 7/photo.
Gaps/inference: Filled windows noted in text not distinguished.

## Judge reviews

# Independent judge — 84002924 Gesler, Edward R., House (eddy, New Mexico)

Judge did not sculpt this model. Compared candidate render (`84002924-render.png`, 4 azimuths; stage-2 render `84002924-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 4/3/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: West bay window and shingled pent roofs at gable bases weak; windows pale slabs
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
1.5-story cross-gable artificial-stone Queen Anne, yellow paint, inset NW porch and point-in-footprint match are good. Gable clapboard/fish-scale siding, two windows per gable and belt course at quarter height are only hinted.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: smooth lintels/sills and filled windows not distinguished. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.
