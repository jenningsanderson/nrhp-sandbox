---
nrhp_ref: '82000209'
name: Hottes, Fred, House
state: idaho
county: ada
city: Boise
address: 509 W. Hays St.
gers_id: b5c20de3-402e-4ab0-a4c6-f5ccb0d6d463
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.195414
lat: 43.6192055
eave_height_m: 5.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000209.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000209.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000209
sculpt: sculpt.py
anchor:
  lon: -116.195414
  lat: 43.6192055
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000bed9c66810c5dc0c2dceee53ecf45408f19a88c7f0c5dc06138d73043cf454011aad4ec810c5dc018247d5a45cf45408d7dc9c6830c5dc07ac8940f41cf45400bed9c66810c5dc0c2dceee53ecf4540
  bbox:
  - -116.195543
  - 43.619107
  - -116.195285
  - 43.619304
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 82000209 — Hottes, Fred, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"large shingled colonial...very large deep-eaved shingle gables; stone-veneered rectangular body, beveled bays either side; deep porch inset under front slope; massive front dormer with balcony under pedimented gable...Tuscan columns". Photo front.

## Match decision

Point-in chosen b5c20de3 v2 score90 dist0 area236m2, 14.6x17.8m; bb56a146 SE across Hays rejected. Outline overstates house depth (porch/appendages merged), hence too-big; inset with plinth.
Anchor = footprint ring vertex-mean (-116.195414, 43.6192055), never the NRHP point
(-116.19537248299997, 43.619187139000076).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -35° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 5.2 m / total 9.4 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.58, 0.52, 0.44, 1], roof [0.38, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Diamond attic light plain; sunporch omitted.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: massive front dormer has no balcony and beveled side bays do not read
footprintProblem: too-big

Stone-veneered body, deep porch with columns and large gables give the right general colonial form. The dormer/balcony, pediment and side bays are substantially simplified, upper shingles are plain, and the too-big footprint caps the verdict.

Fix round (stage-5, one round, scores/verdict unchanged): massive dormer given balcony deck, balustrade and pediment overlay, shingle-tone dormer/upper/gables; beveled side bays deepened within outline with sash on front and bevels. Too-big cap remains as judged. Plinth cap clipped.

## Re-judge (stage-5)

Scores: 4/3/3/4/2 = 3.2
Verdict: HELD
Largest discrepancy: merged too-big outline leaves the house inset on a plinth slab
footprintProblem: too-big

Candidate byte-identical to stage-5. Massive dormer balcony with balustrade and pediment, stone-veneered body, deep columned porch, large shingle gables and beveled side bays with bevel sash verified; too-big footprint caps the verdict at HELD despite the improved mean.
