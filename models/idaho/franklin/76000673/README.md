---
nrhp_ref: '76000673'
name: Cowley, Matthias, House
state: idaho
county: franklin
city: Preston
address: 110 S. 1st St., E.
gers_id: b7cbaa6e-152b-497a-b999-0d874f2a4429
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.87447
lat: 42.0938695
eave_height_m: 5.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000673.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000673.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000673
sculpt: sculpt.py
anchor:
  lon: -111.87447
  lat: 42.0938695
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000395fecbdf8f75bc076fc1708020c45406a4b1de4f5f75bc076fc1708020c45406a4b1de4f5f75bc00f9bc8cc050c4540395fecbdf8f75bc00f9bc8cc050c4540395fecbdf8f75bc076fc1708020c4540
  bbox:
  - -111.874557
  - 42.093812
  - -111.874383
  - 42.093927
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000673 — Cowley, Matthias, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1895 locally quarried stone house, two-and-a-half-story gabled forms at right angles making a T plan, entry porch at the intersection (formerly longer; small south-door porch removed), shingled shed dormers lighting upstairs bedrooms, segmental stone arches over rectangular double-hung sash, two chimneys in photo. Photo 1 viewed: front gable facing street (west, 110 S. 1st E.), cross-gable wing behind, dormer on front-gable slope, entry recessed at T intersection south of front gable.

## Match decision

Point-in-footprint, corrected score 90.0, dist 0.0 m, area 182.7 m2, 14.4x12.7 m; margin over next candidate (25.1, a 45 m2 outbuilding west).
Chosen GERS `b7cbaa6e-152b-497a-b999-0d874f2a4429` v1, corrected score 90.0, dist 0.0 m,
area 182.7 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-111.87447, 42.0938695), never the NRHP point
(-111.87444112099996, 42.09384697400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u=east, v=north),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 5.2 m / total 8.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps: T plan fitted inside rectangular Overture outline; porch extent and dormer count from single photo, unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Awaiting independent judge. No judge scores claimed.

## Stage-5 fix (2026-12-30)

Stage-5 fix: all pointed/round arch windows replaced with rectangular sash under shallow segmental heads; entry porch rebuilt as a real recessed porch (deck, posts, shed roof) inside the footprint outline instead of a flat canopy outside it; shed (not gabled) dormers; invented regular N/E upper grid broken to sparse photo-rhythm openings. T-plan massing, chimneys and west gable front retained.

`rounds/stage-5.gltf` = corrected `candidate.gltf`; awaiting independent re-judge. Held status and judge scores unchanged; no JUDGE.md/index edits.

## Stage-6 fix (2026-12-30)

Stage-6 fix: E-W mirror inside the same rectangular footprint per the 'Looking Southwest' caption (camera NE): front gable now faces east, cross wing and recessed entry porch mirrored to the south-west, dormers/chimneys/sparse rear openings mirrored with it. Regression check vs stage-5: identical bounds/triangle count, segmental sash and real porch retained, no floating geometry.

`rounds/stage-6.gltf` = corrected `candidate.gltf`; awaiting independent re-judge. Held status and judge scores unchanged; no JUDGE.md/index edits.
