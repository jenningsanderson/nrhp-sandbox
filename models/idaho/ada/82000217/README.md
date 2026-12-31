---
nrhp_ref: '82000217'
name: Kieldson Double House
state: idaho
county: ada
city: Boise
address: 413-415 Jefferson St.
gers_id: 5b8a4cd1-9e43-47ac-b592-1de28506582d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.1977902
lat: 43.615804925
eave_height_m: 7.9
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000217.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000217.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000217
sculpt: sculpt.py
anchor:
  lon: -116.1977902
  lat: 43.615804925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e14b3cfba50c5dc0d514b7c0d4ce454068ca4e3fa80c5dc0037976f9d6ce4540fc4fa335ab0c5dc09b221ba3d0ce4540df11baf0a80c5dc0027e326bcece4540e14b3cfba50c5dc0d514b7c0d4ce4540
  bbox:
  - -116.1979498
  - 43.6156744
  - -116.1976307
  - 43.6159355
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000217 — Kieldson Double House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"two-story brick stone flat-roofed corbel table, rectangular, two prominent two-story bays either side front, three-sided beveled bay to street, entrances side by side between bays under hipped porch slender Doric columns on shingled walls, broad common stair, stone basement, continuous stone bands". Photo front.

## Match decision

Chosen 5b8a4cd1 v2 dist12.5 area348m2: street-frame width 13.4m = documented west 44ft2in lot frontage; nearest c265be6d is only 8.9m wide, inconsistent with lot/photo, rejected. Depth 25.9m merges rear porches, hence too-big; house inset front with plinth.
Anchor = footprint ring vertex-mean (-116.1977902, 43.615804925), never the NRHP point
(-116.19752473299997, 43.61578068700004).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -35° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 7.9 m / total 8.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.6, 0.4, 0.3, 1], roof [0.42, 0.4, 0.38, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Rear kitchen/sleeping porches compressed into plinth zone.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: 25.9 m depth merges rear porches; two-story front bays do not protrude convincingly
footprintProblem: too-big

Rejecting the 8.9 m nearest candidate for the 13.4 m width matching the documented 44 ft 2 in lot frontage is credible, and brick walls, stone bands, corbel table, hipped entry porch and sash rhythm match the photo. Depth remains too-big with house inset on a plinth, which caps the verdict; broad common stair is also absent.

Fix round (stage-5, one round, scores/verdict unchanged): front bays deepened to protrude convincingly with sash on front and bevels; broad common stair rebuilt as steps inside outline; shingled porch wall tone. Too-big cap remains as judged. Plinth cap clipped.

## Re-judge (stage-5)

Scores: 3/4/3/4/2 = 3.2
Verdict: HELD
Largest discrepancy: 25.9 m depth merges rear porches and leaves the house inset on a plinth slab
footprintProblem: too-big

Candidate byte-identical to stage-5. Deepened two-story front bays with front/bevel sash, broad common stair inside outline, brick walls, stone bands, corbel table and hipped entry porch verified; too-big footprint caps the verdict at HELD despite the improved mean.
