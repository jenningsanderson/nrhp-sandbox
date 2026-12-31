---
nrhp_ref: '82000378'
name: Nesbit, G. V., House
state: idaho
county: washington
city: Weiser
address: 308 W. Liberty
gers_id: 34971fcd-0611-4313-9ad8-23fb0a631874
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.972942738
lat: 44.249359875
eave_height_m: 6.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000378.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000378.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000378
sculpt: sculpt.py
anchor:
  lon: -116.972942738
  lat: 44.249359875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d09cf529473e5dc06515db49e91f4640716ce289453e5dc0488c9e5be81f46409beb8f8b453e5dc0364fbf55e81f4640ef1d3526443e5dc04273428de71f46406db87eb0423e5dc0810871e5ec1f4640a2557776433e5dc03fd12b54ed1f4640a23e6e64433e5dc098309a95ed1f46407183eb9b453e5dc098ce3ddaee1f4640d09cf529473e5dc06515db49e91f4640
  bbox:
  - -116.9730935
  - 44.2492539
  - -116.9728204
  - 44.2494767
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000378 — Nesbit, G. V., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-3 independent judge HELD (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Double-level bungalow, full two stories, two-story gabled cross-wing, main block hipped to rear of cross-wing, hip-roofed outset two-story sleeping porch beyond, narrow clapboard siding, front gables square-shingled with figure-four brackets/half-timber strips/small square attic lights, entry right of center under gabled overdoor on square posts, tripartite sitting-room window left of entry, exposed rafters, corbelled brick interior chimney, stone retaining wall. Photo view from southeast.

## Match decision

Chosen candidate 0 score 31.7 dist 8.3m area 314.9m2: nearest <=25m on W. Liberty, assumptive flagged, margin 16.8. Footprint includes cross-wing/sleeping porch. No duplicate GERS.
Anchor = footprint ring vertex-mean (-116.972942738, 44.249359875), never the NRHP point
(-116.97281813999996, 44.24921729500005).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 68°, front at low v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and plain dark sash/arch/Gothic windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/crosses as documented; lettering not modelled.

Heights eave 6.0 m / total 9.2 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.78, 0.72, 0.6, 1], roof [0.34, 0.3, 0.26, 1], accent (dark glazing) [0.13, 0.15, 0.17, 1], texture clapboard.
Gaps: Sleeping porch/cross-wing split within footprint approximate; diamond attic lights modelled plain square. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 judge fix

Stage-3 judge mean 2.90, footprint fit 2.5, footprintProblem too-big (merged recorded as too-big where applicable; cap stands, quality improved only). Shingled front gable with half-timber strips, distinct glazed sleeping porch both floors, enlarged gabled overdoor on square posts, added cross-wing/side/rear openings, non-beige clapboard colour. Footprint cap stands. Wall colour now renders via baseColorFactor over near-white texture; accent glazing [0.10, 0.14, 0.18]; plain sash, no X/star windows. Verified no-argument run writes candidate.gltf identical to rounds/stage-5.gltf.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in cache-tranche2-8. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; too-big/unsure-match (and merged/too-small) footprints capped honestly.

Scores: 3/3/2.5/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Two-storey gabled cross-wing and hip-roofed sleeping porch read as one low wide mass with blank side walls and a token entry overdoor; 314.9 m2 assumptive footprint (score 31.7) is oversize for the house, capping fit.
footprintProblem: too-big

Final scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Sleeping-porch window band and entry overdoor improved, but cross-wing/hip mass still reads as one wide block with blank walls on an oversize footprint.
footprintProblem: too-big
