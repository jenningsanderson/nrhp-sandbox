---
nrhp_ref: '82000379'
name: Numbers, Dr. J. R., House
state: idaho
county: washington
city: Weiser
address: 240 W. Main St.
gers_id: 413cc18c-0b22-4226-b273-2fa4743edb0b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.97280425
lat: 44.247445
eave_height_m: 6.3
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000379.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000379.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000379
sculpt: sculpt.py
anchor:
  lon: -116.97280425
  lat: 44.247445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000df7998ac403e5dc02a1087b6ad1f4640d854ccf7423e5dc01ea44c0faf1f4640961aeb2c443e5dc0de7eafd7aa1f46409d3fb7e1413e5dc0ebeae97ea91f4640df7998ac403e5dc02a1087b6ad1f4640
  bbox:
  - -116.9729111
  - 44.2473601
  - -116.9726974
  - 44.2475299
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000379 — Numbers, Dr. J. R., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-3 independent judge HELD (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Colonial Revival boxy house, symmetrically planned, pyramidal hipped roof, hip dormers front/rear with tripled small windows, cross-facade stone porch (random-coursed rock-faced stone walls/pillars, solid rough-hewn central posts, gabled overdoor with half-timber-like framework), brick first story, polygonal beveled bays left front/right rear, stone sills/continuous upper lintel, flared second floor with shaped-shingle bands, double-hung sash. Photo view from south-southwest.

## Match decision

Chosen candidate 0 score 35.1 (>=34) dist 4.9m area 185.5m2 12.1x15.5m, margin 7.7, W. Main St frontage. No duplicate GERS.
Anchor = footprint ring vertex-mean (-116.972804250, 44.247445000), never the NRHP point
(-116.97281899499995, 44.247326617000056).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -22°, front at low v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and plain dark sash/arch/Gothic windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/crosses as documented; lettering not modelled.

Heights eave 6.3 m / total 9.0 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.52, 0.27, 0.2, 1], roof [0.33, 0.3, 0.27, 1], accent (dark glazing) [0.13, 0.15, 0.17, 1], texture brick.
Gaps: Beveled bays approximated as shallow boxes; stone porch pillars as columns/boxes. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 judge fix

Stage-3 judge mean 3.10, footprint fit 3.5, footprintProblem none (merged recorded as too-big where applicable; cap stands, quality improved only). Brick first storey / flared shingle second floor split, large hip dormers with tripled windows, stone porch pillars/low walls/central posts/gabled overdoor, beveled bays as prisms with windows, added side/rear openings. Wall colour now renders via baseColorFactor over near-white texture; accent glazing [0.10, 0.14, 0.18]; plain sash, no X/star windows. Verified no-argument run writes candidate.gltf identical to rounds/stage-5.gltf.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in cache-tranche2-8. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; too-big/unsure-match (and merged/too-small) footprints capped honestly.

Scores: 3.5/3/2.5/3/3.5 = 3.10
Verdict: HELD
Largest discrepancy: Hip dormers with tripled windows read as small gabled dormers and the random-coursed stone porch, beveled bays and flared shingled second floor are simplified to a flat porch roof over uniform brick; side elevations have a single bay.
footprintProblem: none

Final scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Triple-window hip dormers and stone porch now read, but beveled bays and flared shingled second floor remain simplified.
footprintProblem: none
