---
nrhp_ref: '82000281'
name: Law, Oren, House and Outbuildings
state: idaho
county: bear-lake
city: Paris
address: 592 Main St.
gers_id: 09332329-b012-41b7-b56d-83ab49ed9c1d
overture_version: 1
status: finished
held_reason: null
lon: -111.40053549999999
lat: 42.241015
eave_height_m: 3.0
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000281.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000281.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000281
sculpt: sculpt.py
anchor:
  lon: -111.40053549999999
  lat: 42.241015
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c4b12e6ea3d95bc078279f1edb1e4540c4b12e6ea3d95bc08bfa2477d81e4540c5ff1d51a1d95bc062670a9dd71e4540c5ff1d51a1d95bc078279f1edb1e4540c4b12e6ea3d95bc078279f1edb1e4540
  bbox:
  - -111.4006
  - 42.240955
  - -111.400471
  - 42.241062
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000281 — Law, Oren, House and Outbuildings

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Oren Law hall-and-parlor house 592 Main: one-story unpainted shiplap, 45-degree gable roof lateral facade central door flanked by 2/2 sash, offset window each gable end, corbelled central chimney, square board-and-batten rear ell lean-to, stone foundation, wooden stoop. Log barn and frame outhouse behind not modelled (separate footprints). Photo from northwest.

## Match decision

Point-in chosen 09332329 v1 score90.0 dist0.0 area110.5m2 10.6x11.9m; house modelled inset at hall-and-parlor scale, remainder demoted to plinth. East 95e6f156 (58.5m2) is a separate outbuilding footprint, not modelled here.
Anchor = footprint ring vertex-mean (-111.40053549999999, 42.241015), never the NRHP point
(-111.40048807599999, 42.24103345100008).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 3.0 m / total 5.4 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.55, 0.48, 0.4, 1], roof [0.4, 0.36, 0.32, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Ell extent and rear openings from text/photo proportion; barn/outhouse flagged not modelled.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000281

Scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: The board-and-batten rear ell renders as a blank cream block rather than weathered unpainted siding.
footprintProblem: one-of-several

Hall-and-parlor form is correct: one story, steep 45-degree lateral gable, central door flanked by sash on the lateral facade, offset window in each gable end, corbelled central chimney, and square lean-to rear ell, in dark unpainted shiplap texture. Point-in-footprint match; log barn/outhouse are separate footprints, hence one-of-several (not a cap), and the demoted plinth remainder is low and does not dominate. Stoop/railing detail is minimal.
