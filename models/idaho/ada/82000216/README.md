---
nrhp_ref: '82000216'
name: Jones, T. J., Apartments
state: idaho
county: ada
city: Boise
address: 10th St. and Fort
gers_id: 780b6419-5a95-4670-82f3-c7d9df5ac196
overture_version: 2
status: finished
held_reason: null
lon: -116.19990409999998
lat: 43.622549433333326
eave_height_m: 7.8
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000216.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000216.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000216
sculpt: sculpt.py
anchor:
  lon: -116.19990409999998
  lat: 43.622549433333326
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000abd4473bc90c5dc0b9ca6ec1adcf45400b708b43c70c5dc0d51929a5b1cf4540e59e09a8cb0c5dc09146054eb6cf4540f511f8c3cf0c5dc077932930aecf4540026d61cccc0c5dc0c065040aabcf4540925e2fa8ca0c5dc0bec92544afcf4540abd4473bc90c5dc0b9ca6ec1adcf4540
  bbox:
  - -116.200181
  - 43.6224072
  - -116.1996621
  - 43.622751
publishable: true
footprint_problem: none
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

# 82000216 — Jones, T. J., Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"L-shaped two-story apartments corner Tenth/Fort, cupolaed finialed corner turret, buff brick Boise stone, stone foundation/porch parapets, continuous stone sills/lintels, corbel table parapet, pedimental parapet ornaments, outset entry porches Doric columns hipped roofs, sleeping porches west wing". Photo corner.

## Match decision

Point-in chosen 780b6419 v2 score90 dist0 area756m2 L-outline matching documented L plan; distant candidates rejected.
Anchor = footprint ring vertex-mean (-116.19990409999998, 43.622549433333326), never the NRHP point
(-116.19991128899994, 43.62273058300008).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -35° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 7.8 m / total 11.4 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.72, 0.58, 0.42, 1], roof [0.42, 0.4, 0.38, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Blind arch/name ornament simplified; rear garage omitted (inside L court not in outline).
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/2/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: detached floating window rectangles off the wall in end and iso views, plus large blank wall runs
footprintProblem: none

L-shaped two-story massing in the matching L footprint, corner turret with cupola cap, entry porches and buff-brick walls are strong. But floating openings are a genuine geometry fault in the glTF, sleeping porches and stone sill/lintel/corbel detail are weak, and openings score below the minimum.

Fix round (stage-5, one round, scores/verdict unchanged): detached floating windows removed/re-seated on real walls (east face, inner-L courtyard face, south end); continuous stone sill/lintel bands added; sleeping porches wall material. Plinth cap clipped.

## Re-judge (stage-5)

Scores: 4/4/3/3/4 = 3.6
Verdict: PASS
Largest discrepancy: corner turret cupola and corbel/pedimental parapet ornaments remain understated against the NPS photo
footprintProblem: none

Candidate byte-identical to stage-5. L-shaped buff-brick massing in the matching L footprint, corner turret, entry and sleeping porches, continuous stone sill/lintel bands, and windows re-seated on real walls with no floating rectangles in iso/plan verified. Mean 3.6, no category below 3, footprint fit 4, no cap: PASS.
