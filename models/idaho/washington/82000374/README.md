---
nrhp_ref: '82000374'
name: Butterfield Livestock Company House
state: idaho
county: washington
city: Weiser
address: N of Weiser on Jenkins Creek Rd.
gers_id: 81bb0cc0-ade4-45f3-ac8e-c449c7e9920c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.994035238
lat: 44.258068575
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000374.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000374.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000374
sculpt: sculpt.py
anchor:
  lon: -116.994035238
  lat: 44.258068575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000916bf9379e3f5dc04466d3b606214640916bf9379e3f5dc014e236bf06214640f898fedb9b3f5dc04466d3b606214640519c48d59b3f5dc02afeef880a214640790f86f09e3f5dc04e78ae940a2146406dee9ef29e3f5dc07ebacb8f092146402b9db415a03f5dc07ebacb8f092146402b9db415a03f5dc04466d3b606214640916bf9379e3f5dc04466d3b606214640
  bbox:
  - -116.9941458
  - 44.2580174
  - -116.9938863
  - 44.2581354
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000374 — Butterfield Livestock Company House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-3 independent judge HELD (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1918 two-story brick-and-half-timber house, west side of Jenkins Creek Rd; lower red brick, inset open cross-facade porch on doubled square posts over low brick walls, upper stucco with fictive half-timber strips over double frieze boards, low-pitched hip-and-ridge main roof with large hip dormers front/rear (three square windows), exposed rafters, plan 31x55 ft with small one-story ell at left rear (kitchen/rear porch/bath), centered parapeted porch steps, entrance left of center, brick chimney on north wall, triple living-room window. Photo view from east.

## Match decision

Chosen candidate 0 score 29.9 dist 10.1m area 248.1m2: nearest <=25m, Jenkins Creek Rd address, assumptive flagged; margin 17.5 over next. Footprint larger than 31x55ft plan (porch/ell included), modelled main+porch+rear ell within it, not overscaled. No duplicate GERS.
Anchor = footprint ring vertex-mean (-116.994035238, 44.258068575), never the NRHP point
(-116.99411069899998, 44.258223558000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 90°, front at low v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and plain dark sash/arch/Gothic windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/crosses as documented; lettering not modelled.

Heights eave 6.2 m / total 8.6 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.55, 0.25, 0.18, 1], roof [0.35, 0.3, 0.26, 1], accent (dark glazing) [0.13, 0.15, 0.17, 1], texture brick.
Gaps: Footprint exceeds documented plan; porch/ell extents from footprint+text. Half-timber strips represented by upper band/boxes, not full pattern. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 judge fix

Stage-3 judge mean 2.80, footprint fit 2.5, footprintProblem too-big (merged recorded as too-big where applicable; cap stands, quality improved only). Stucco/half-timber upper storey in distinct trim material over red-brick lower (wall baseColorFactor), half-timber strips, large hip dormers front/rear with three square windows replacing small gabled dormers, brick porch low wall, added side/rear/ell openings. Footprint cap stands. Wall colour now renders via baseColorFactor over near-white texture; accent glazing [0.10, 0.14, 0.18]; plain sash, no X/star windows. Verified no-argument run writes candidate.gltf identical to rounds/stage-5.gltf.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in cache-tranche2-8. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; too-big/unsure-match (and merged/too-small) footprints capped honestly.

Scores: 3/3/3/2.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: All-red-brick walls lose the stucco/half-timber upper storey and the large hip dormers read as small gabled dormers; 248.1 m2 assumptive footprint (score 29.9) is well over the documented 31x55 ft plan plus ell/porch, capping footprint fit.
footprintProblem: too-big

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Stucco/half-timber upper storey and triple-window hip dormers now read with no stage-3 regression, but the oversize assumptive footprint still exceeds the documented 31x55 ft plan plus ell/porch.
footprintProblem: too-big
