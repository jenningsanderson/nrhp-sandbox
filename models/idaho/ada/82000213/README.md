---
nrhp_ref: '82000213'
name: Jackson, Orville, House
state: idaho
county: ada
city: Eagle
address: 127 South Eagle Rd.
gers_id: 8465b9e4-be84-48cf-b6bb-1c9067e43f92
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.35459700000001
lat: 43.694044
eave_height_m: 3.4
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000213.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000213.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000213
sculpt: sculpt.py
anchor:
  lon: -116.35459700000001
  lat: 43.694044
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000023a30392b0165dc02e8eca4dd4d8454023a30392b0165dc0fc6d4f90d8d845401c7e37ddb2165dc0fc6d4f90d8d845401c7e37ddb2165dc02e8eca4dd4d8454023a30392b0165dc02e8eca4dd4d84540
  bbox:
  - -116.354667
  - 43.693979
  - -116.354527
  - 43.694109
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

# 82000213 — Jackson, Orville, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"one-and-a-half Tudoresque, clinker brick, stucco half-timber gables, T-shaped: lateral block left, front bedroom/bath/rear garage cross-wing right with big front gable, broad tall patterned chimney midway front lateral wing, asymmetrical gable roof long to entry". Photo front.

## Match decision

Chosen 8465b9e4 v3 dist16.4 area162m2, 11.3x14.4m west of Eagle Rd point; 02a99307 (33m south) and 66b31aa1 (180m) rejected. Point offset on large lot leaves unsure-match; T-plan inset with plinth.
Anchor = footprint ring vertex-mean (-116.35459700000001, 43.694044), never the NRHP point
(-116.35433052999997, 43.69393809200005).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 3.4 m / total 7.8 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.58, 0.36, 0.28, 1], roof [0.4, 0.36, 0.32, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Half-timber pattern as trim gable; diamond lights plain.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 2/2/2/3/2 = 2.2
Verdict: HELD
Largest discrepancy: cross-wing roof is an overshooting slab and half-timber gable is plain; match itself is unsure
footprintProblem: unsure-match

Clinker-brick walls, T-plan intent, front chimney and garage are present, but openings are sparse, the patterned chimney and stucco half-timbering do not read, and roof geometry breaks down in plan and iso. The README's unsure-match caps the verdict at HELD.

Fix round (stage-5, one round, scores/verdict unchanged): cross-wing roof contained to the upper cross-wing (no overshooting slab), garage given its own low gable; stucco gables given dark half-timber strips clipped to gable slopes; extra openings. Unsure-match cap remains as judged. Plinth cap clipped.

## Re-judge (stage-5)

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: match itself is unsure and openings remain sparse against the Tudoresque photo
footprintProblem: unsure-match

Candidate byte-identical to stage-5. Cross-wing roof contained with no overshooting slab, garage low gable, stucco half-timber strips, clinker-brick walls and front chimney verified; unsure-match footprint caps the verdict at HELD.
