---
nrhp_ref: '82000202'
name: Fritchman, H. K., House
state: idaho
county: ada
city: Boise
address: 1207 W. Hays St.
gers_id: dbb6f59e-3319-4639-a9cf-1ca0596d1163
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.20376125
lat: 43.623436475
eave_height_m: 4.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000202.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000202.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000202
sculpt: sculpt.py
anchor:
  lon: -116.20376125
  lat: 43.623436475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000695021c0c0d5dc01b289595cbcf454066ba7c900a0d5dc0eca93011cacf454084c256bf080d5dc0de793df3cdcf45403cdfaa460a0d5dc07838cb76cfcf45400695021c0c0d5dc01b289595cbcf4540
  bbox:
  - -116.2038641
  - 43.6233541
  - -116.2036589
  - 43.6235188
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000202 — Fritchman, H. K., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"rectangularly planned shingled colonial...one-story columned and pedimented porch outset at right front...paired Doric columns...front dormer...beveled bay on west wall...oval stairhall light"; east side four sash. Photo from northwest.

## Match decision

Chosen dbb6f59e v2 dist25.0 area145m2, 9.3x15.9m street-frame, the only house-sized footprint near 1207 W Hays on the correct side; top-scored 99175e1b is 345m away and 1f90e9f5 270m away, both rejected. Point offset leaves identity not fully proven, hence unsure-match; rear depth inset with plinth.
Anchor = footprint ring vertex-mean (-116.20376125, 43.623436475), never the NRHP point
(-116.20337316599995, 43.623385032000044).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -35° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 4.4 m / total 8.4 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.84, 0.8, 0.7, 1], roof [0.36, 0.34, 0.32, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Oval light as disc; rear enclosed porch simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: identity of the chosen footprint 25 m from the NRHP point is not proven
footprintProblem: unsure-match

The shingled colonial massing, pedimented columned porch, front dormer and oval light are recognisable, though gables are plain and the beveled west bay is weak. The README itself leaves the match unsure, which caps the verdict at HELD regardless of the model's other merits.

Fix round (stage-5, one round, scores/verdict unchanged): upper story/gables/porch pediment now shingle-tone; west wall inset so beveled bay sits inside outline with sash on front and both bevels; roof steepened. Identity/unsure-match cap remains as judged. Plinth cap clipped.

## Re-judge (stage-5)

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: identity of the chosen footprint 25 m from the NRHP point is not proven
footprintProblem: unsure-match

Candidate byte-identical to stage-5. Shingle-tone upper/gables/pediment, beveled west bay inside outline with sash, pedimented columned porch, dormer and oval light read well, but the unsure-match footprint caps the verdict at HELD.
