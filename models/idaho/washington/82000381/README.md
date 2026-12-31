---
nrhp_ref: '82000381'
name: Sommercamp, Mary Elizabeth, House
state: idaho
county: washington
city: Weiser
address: 411 W. 3rd St.
gers_id: b47313e9-27a6-4e73-8b56-9fb2a257e12f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.9742741
lat: 44.24693785
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000381.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000381.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000381
sculpt: sculpt.py
anchor:
  lon: -116.9742741
  lat: 44.24693785
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000009746825f593e5dc03444ba449a1f46406766c11f593e5dc0999361269b1f46403e46d49f583e5dc0217134ec9c1f4640fb78e8bb5b3e5dc0504bbdb89e1f46405479967b5c3e5dc0631e43119c1f46407295dd825b3e5dc0f825d1819b1f4640ef40f8ab5b3e5dc0ceeedaef9a1f464014f29c88593e5dc0a0cc9ab3991f46409746825f593e5dc03444ba449a1f4640
  bbox:
  - -116.9743947
  - 44.2468781
  - -116.9741592
  - 44.2470313
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000381 — Sommercamp, Mary Elizabeth, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-3 independent judge HELD (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story frame Colonial Revival/Queen Anne house around hip-and-ridge central block, gabled extensions in three directions (deepest south, shallower east front toward Third St, shallowest north), open wraparound porch between south/east extensions on Tuscan columns with sunburst overdoor gable, second porch southwest, shaped shingles/half-round lights in gables, dentil eaves, pedimented gables, plain clapboard two stories, stone retaining wall. Photo view from southeast.

## Match decision

Chosen candidate 0 score 29.8 dist 10.2m area 180.8m2: nearest <=25m on W. 3rd St, assumptive flagged, margin 14.1. No duplicate GERS.
Anchor = footprint ring vertex-mean (-116.974274100, 44.246937850), never the NRHP point
(-116.97419699399995, 44.246786744000076).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 68°, front at low v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and plain dark sash/arch/Gothic windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/crosses as documented; lettering not modelled.

Heights eave 6.4 m / total 9.6 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.82, 0.78, 0.68, 1], roof [0.32, 0.29, 0.26, 1], accent (dark glazing) [0.13, 0.15, 0.17, 1], texture clapboard.
Gaps: Three gabled extensions simplified to front/side gables over hip core; sunburst not modelled. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 judge fix

Stage-3 judge mean 2.90, footprint fit 3, footprintProblem unsure-match (merged recorded as too-big where applicable; cap stands, quality improved only). Three gabled extensions made explicit (east-front, south, north) with shingle gables, wraparound porch return, sunburst gable light/rays, dentil eaves, added rear/side openings. Match cap stands. Wall colour now renders via baseColorFactor over near-white texture; accent glazing [0.10, 0.14, 0.18]; plain sash, no X/star windows. Verified no-argument run writes candidate.gltf identical to rounds/stage-5.gltf.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in cache-tranche2-8. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; too-big/unsure-match (and merged/too-small) footprints capped honestly.

Scores: 3/2.5/2.5/3.5/3 = 2.90
Verdict: HELD
Largest discrepancy: Three gabled extensions and the wraparound porch between them read as a hip core with porch fragments and blank rear/side walls; sunburst gable detail is absent and the match is assumptive (score 29.8), capping fit.
footprintProblem: unsure-match

Final scores: 3/3.5/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: Openings and round gable light improved, but wraparound porch still reads as fragments, small detached bits float at the eaves, and the match is assumptive.
footprintProblem: unsure-match
