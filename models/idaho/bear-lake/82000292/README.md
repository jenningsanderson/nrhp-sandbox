---
nrhp_ref: '82000292'
name: Poulson, Jim, House
state: idaho
county: bear-lake
city: Paris
address: 146 E. 1st, North
gers_id: e3ba4c0a-8ced-4dc1-b342-c1a83fe1ff48
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.397099
lat: 42.228731249999996
eave_height_m: 4.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000292.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000292.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000292
sculpt: sculpt.py
anchor:
  lon: -111.397099
  lat: 42.228731249999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a59f70766bd95bc024d236fe441d45405f419ab168d95bc024d236fe441d4540778368ad68d95bc0b1c22d1f491d4540bde13e726bd95bc0813e9127491d4540a59f70766bd95bc024d236fe441d4540
  bbox:
  - -111.397184
  - 42.228668
  - -111.397014
  - 42.228795
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000292 — Poulson, Jim, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Jim Poulsen house 146 E 1st North 1904 Queen Anne 1.5-story: approximately square body steep close-eaved hip-and-ridge roof, shiplap below shaped shingle above, large gabled ell left with clipped corners half-octagonal bay pair sash front single sides, hexagonal-shingle gable sash+scroll ornament, shed porch right turned bracketed posts spindle eave row covering entries, pair sash right of main entry, pair upper sashes above porch under small ridged gable sunburst, two interior chimneys ridge ends. Photo from northwest.

## Match decision

Assumptive chosen e3ba4c0a v2 score35.2 dist4.8m area195m2 14.0x14.1m; similar 77f400ed 13.7x13.7m at 13.7m rejected as farther neighbour, identity flagged unsure-match.
Anchor = footprint ring vertex-mean (-111.397099, 42.228731249999996), never the NRHP point
(-111.39695656399999, 42.228707264000036).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 4.6 m / total 7.2 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.78, 0.74, 0.66, 1], roof [0.42, 0.38, 0.34, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Ell/porch left-right from photo; bay clipped corners simplified prism.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000292

Scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity is unproven: a similar square footprint 13.7 m away is a plausible neighbour, so the assumptive match cannot be confirmed.
footprintProblem: unsure-match

Model follows the Queen Anne description: approximately square 1.5-story body, steep close-eaved hip roof, shiplap below with plain cream shingle zone above, large gabled ell with bay pair sash, shed porch, pair of upper sashes under a small gable with round sunburst, and two ridge chimneys. The ell roof reads pyramidal and openings are plain slabs. Unsure-match caps the verdict.

## Fix round (stage-5)

Ell gable changed from roof material (pyramidal read) to wall material; upper shingle zone in wall material with transition band and shingle courses instead of plain cream; upper gable/dormer in wall material; framed sash. Unsure-match cap remains; no identity evidence fabricated.
Scores/verdict above unchanged; separate re-judge follows.

Final scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity remains unproven: a similar square footprint 13.7 m away is a plausible neighbour, so the assumptive match cannot be confirmed and unsure-match caps the verdict.
footprintProblem: unsure-match

Fix verified: ell gable is wall material rather than a roof-material pyramid, upper shingle zone has wall material with transition band/courses, upper gable/dormer in wall material, framed sash throughout. Queen Anne massing (square 1.5-story body, steep hip roof, gabled ell with bay sash, shed porch, upper sash pair with round sunburst, two ridge chimneys) follows the evidence with no regression; openings remain plain dark slabs.
