---
nrhp_ref: '82000283'
name: Linvall, J. L., House and Outbuilding
state: idaho
county: bear-lake
city: Paris
address: E. 2nd, South
gers_id: a8a787c9-3b73-4fa5-ab6d-b846da37241b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.394614125
lat: 42.22276575
eave_height_m: 2.9
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000283.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000283.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000283
sculpt: sculpt.py
anchor:
  lon: -111.394614125
  lat: 42.22276575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d8857a5542d95bc0dbaa7f6b821c4540a44ade4a40d95bc0ff52509b821c454021dfef6140d95bc063409bc1841c45408bba206c42d95bc03f98ca91841c4540d8857a5542d95bc0dbaa7f6b821c4540
  bbox:
  - -111.3946791
  - 42.2227301
  - -111.3945491
  - 42.2228014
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

# 82000283 — Linvall, J. L., House and Outbuilding

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

J.L. Linvall log hall-and-parlor house E 2nd South: round-log two-room section centred front door one window either side, dry stone foundation, shingled gable, stovepipe eastern gable, unpainted frame addition west under same roofline, square frame rear ell offset door/window east. Log outbuilding east separate, not modelled. Photo from southwest.

## Match decision

Assumptive nearest chosen a8a787c9 v1 score33.1 dist6.9m area75m2 10.7x7.9m (score<34, <=25m); no other candidate within 32m. Identity flagged unsure-match.
Anchor = footprint ring vertex-mean (-111.394614125, 42.22276575), never the NRHP point
(-111.39461773699998, 42.222861315000046).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 2.9 m / total 5.0 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.45, 0.36, 0.27, 1], roof [0.44, 0.4, 0.35, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Log/frame junction and ell extent compressed to footprint; outbuilding not modelled.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000283

Scores: 3/3/3/2/2 = 2.60
Verdict: HELD
Largest discrepancy: The round-log section is clad in horizontal clapboard texture and the frame addition/ell are blank cream, so the log/frame material contrast that defines the house is lost.
footprintProblem: unsure-match

Front disposition (centred door, window either side, frame addition west under same roofline, square rear ell, eastern stovepipe) follows Section 7. Identity is not established: assumptive nearest footprint 6.9 m from the NRHP point with no point-in match, so unsure-match caps the verdict regardless of the adequate massing. Gable-end windows are invented.

## Fix round (stage-5)

Round-log courses modelled as protruding horizontal log rows on the log section only; frame addition and rear ell changed from blank cream trim to wall material, invented gable-end windows removed, stone-tone foundation, framed sash. Unsure-match cap remains; no identity evidence fabricated.
Scores/verdict above unchanged; separate re-judge follows.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity remains unproven: assumptive nearest footprint 6.9 m from the NRHP point with no point-in match, so unsure-match caps the verdict.
footprintProblem: unsure-match

Fix verified: protruding round-log courses now read on the log section, frame addition and rear ell are wall material rather than blank cream, invented gable-end windows removed, stone-tone foundation and framed sash present; front disposition (centred door, window either side, western addition, rear ell, eastern stovepipe) follows the evidence with no regression. Log/frame contrast is still muted because both use similar horizontal brown texture, and the identity cap stands.
