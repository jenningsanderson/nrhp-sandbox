---
nrhp_ref: '82000380'
name: Sommer, Morris, House
state: idaho
county: washington
city: Weiser
address: 548 W. 2nd St.
gers_id: 9e116b4d-139f-461c-bfdd-68c351380d66
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.972251315
lat: 44.247777869
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000380.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000380.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000380
sculpt: sculpt.py
anchor:
  lon: -116.972251315
  lat: 44.247777869
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e0000009c33a2b4373e5dc05570d3fab61f4640baed8c00383e5dc0251a4927b71f46409c1c99a2373e5dc0e3f6706eb81f4640770fd07d393e5dc07d2bc885b91f4640fad6e2ae393e5dc04ec1d0d9b81f4640c478cdab3a3e5dc0cbf6216fb91f4640ffeca2433b3e5dc0c63f225cb71f4640773a46683a3e5dc03d00f3dab61f4640ca0a8f473a3e5dc0dec9a7c7b61f4640b224e5933a3e5dc0fccee5bcb51f4640ddc0d31a393e5dc0803d70dfb41f4640f5a67dce383e5dc0613832eab51f46403d9e961f383e5dc074ebda83b51f46409c33a2b4373e5dc05570d3fab61f4640
  bbox:
  - -116.9723672
  - 44.2477073
  - -116.9721457
  - 44.2478492
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000380 — Sommer, Morris, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-3 independent judge HELD (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Frame L-plan Queen Anne house, two primary two-story gabled wings facing streets at corner lot, inset entry/stair-hall between approached through porch with long flared roof flowing from truncated hip, shallow one-story ell rear of wraparound porch, east wing outset upper story over curved bay, screened porch south rear, subsidiary rear gables, triangular gable lights, return eaves, shaped-shingle upper bands, shiplap first story, grouped double-hung sash (three in side ell, four in front bay, sidelights at door), blocky Doric porch posts. Photo view from northeast.

## Match decision

Chosen candidate 0 score 35.4 (>=34) dist 4.6m area 174.7m2 L-shaped 13-vertex outline matching L-plan, margin 2.7 over smaller candidate 1 flagged close. No duplicate GERS.
Anchor = footprint ring vertex-mean (-116.972251315, 44.247777869), never the NRHP point
(-116.97231782299997, 44.247686626000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 158°, front at low v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and plain dark sash/arch/Gothic windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/crosses as documented; lettering not modelled.

Heights eave 6.2 m / total 9.4 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.8, 0.74, 0.62, 1], roof [0.3, 0.27, 0.24, 1], accent (dark glazing) [0.13, 0.15, 0.17, 1], texture clapboard.
Gaps: Flowing flared porch roof simplified to hip porch; curved bay as box; close candidate margin. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 judge fix

Stage-3 judge mean 3.00, footprint fit 3, footprintProblem unsure-match (merged recorded as too-big where applicable; cap stands, quality improved only). Floating L-plan trim band removed, replaced by per-wing shingle bands; shiplap/shingle split, curved bay with grouped sash, long flared porch roof, blocky posts, added grouped/rear/side openings. Match cap stands. Wall colour now renders via baseColorFactor over near-white texture; accent glazing [0.10, 0.14, 0.18]; plain sash, no X/star windows. Verified no-argument run writes candidate.gltf identical to rounds/stage-5.gltf.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in cache-tranche2-8. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; too-big/unsure-match (and merged/too-small) footprints capped honestly.

Scores: 3.5/2.5/2.5/3.5/3 = 3.00
Verdict: HELD
Largest discrepancy: Grouped sash, curved bay and flowing flared porch roof are sparse/simplified and a trim band floats detached around the L-plan in all rotations; match margin over the smaller candidate is only 2.7, capping fit.
footprintProblem: unsure-match

Final scores: 3.5/3.5/3.5/3/3 = 3.30
Verdict: HELD
Largest discrepancy: Grouped sash, curved bay and flared porch roof improved and the floating trim band is gone, but the dark upper band dominates and the match margin is thin.
footprintProblem: unsure-match
