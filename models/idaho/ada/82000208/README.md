---
nrhp_ref: '82000208'
name: Hays, Samuel, House
state: idaho
county: ada
city: Boise
address: 612 Franklin St.
gers_id: dfcc0799-8def-4187-b1b2-fe3dc80176db
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.19709923333333
lat: 43.61953691666667
eave_height_m: 6.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000208.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000208.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000208
sculpt: sculpt.py
anchor:
  lon: -116.19709923333333
  lat: 43.61953691666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000008cb15deb9c0c5dc06f5dd66949cf4540f8e351859a0c5dc0f0fb372f4ecf4540e6b7431e9c0c5dc0c5a464de4fcf4540c1655fc39d0c5dc08bc635994ccf45405b83adc89e0c5dc03d3d5bac4dcf454014a39d899f0c5dc08c3cff2c4ccf45408cb15deb9c0c5dc06f5dd66949cf4540
  bbox:
  - -116.1972374
  - 43.6194279
  - -116.1969312
  - 43.6196249
publishable: false
footprint_problem: wrong-shape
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

# 82000208 — Hays, Samuel, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"six-unit apartment...tall two-story gabled entry-stairhall left of original gabled ell, two-story insert right under shed roof...second story wall shingles, first floor stucco...casements front, Palladian attic light, round-arch porch portal". Photo front.

## Match decision

Point-in chosen dfcc0799 v2 score90 dist0 area232m2; outline is a merged irregular polygon (16.4x20.1m frame), hence wrong-shape; documented blocks inset with plinth. 9a458a8a across Franklin rejected.
Anchor = footprint ring vertex-mean (-116.19709923333333, 43.61953691666667), never the NRHP point
(-116.19697875699995, 43.61955859100004).
footprintProblem: wrong-shape

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -35° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 6.2 m / total 9.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.84, 0.8, 0.7, 1], roof [0.36, 0.34, 0.32, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Rear apartments/terrace simplified; lunette/Palladian as plain lights.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/2/2/2 = 2.4
Verdict: HELD
Largest discrepancy: merged irregular outline, with model roof extending beyond it in plan; steep gables flattened
footprintProblem: wrong-shape

Entry-stairhall, gabled ell and arched portal are hinted at, but the Palladian attic light and round-arch porch character are weak, second-story shingles are plain while the stucco first floor carries clapboard texture, and the wrong-shape footprint caps the verdict.

Fix round (stage-5, one round, scores/verdict unchanged): main block reshaped inside the L outline (roof no longer extends beyond it; west strip capped); pitches steepened; second-story shingle tone over stucco first floor (texture changed); Palladian attic light and round-arch portal strengthened. Wrong-shape cap remains as judged. Plinth cap clipped.

## Re-judge (stage-5)

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Palladian attic light and round-arch porch character remain weak and rear upper wall is largely blank
footprintProblem: wrong-shape

Candidate byte-identical to stage-5. Model contained inside the L outline with steepened pitches, shingle-tone second story over stucco first floor, entry-stairhall/gabled ell and arched portal present; wrong-shape footprint caps the verdict at HELD.
