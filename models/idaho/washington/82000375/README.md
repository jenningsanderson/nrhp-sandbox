---
nrhp_ref: '82000375'
name: Haas, Herman, House
state: idaho
county: washington
city: Weiser
address: 253 W. Idaho St.
gers_id: 8681e001-dba4-43e1-be43-0b412fc9f272
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.97400845
lat: 44.2463418
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000375.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000375.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000375
sculpt: sculpt.py
anchor:
  lon: -116.97400845
  lat: 44.2463418
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b7402729553e5dc0a4d3049b841f4640dbd726ba533e5dc0900eb4a7891f4640d322ec25573e5dc0a1cf91a68b1f4640af8bec94583e5dc0b594e299861f4640b7402729553e5dc0a4d3049b841f4640
  bbox:
  - -116.9741566
  - 44.2462343
  - -116.9738603
  - 44.2464493
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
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

# 82000375 — Haas, Herman, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-3 independent judge HELD (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story Queen Anne-classical house, brick below/shingle above, hip-roofed core with short front-to-back ridge and metal hip knobs, beveled east bay with tent roof, curved west bay and front-left gabled outset, broad hip porch curving across front, entrance right of center under small gable, second-story gazebo porch with conical turret roof/finial above-right of entrance, Doric columns/modillions, stone window trim, Palladian dimple window in front gable. Largest/most imposing Tourtellotte house in Weiser. Photo view from northeast.

## Match decision

REJECTED nearest candidate 0 (score 34.6, 5.4m, 65.7m2 8.1x8.1m): far too small for documented largest two-story house with wraparound porch/turret, an outbuilding-scale block. Chosen candidate 1 score 31.2 dist 8.8m area 330.6m2 18.0x18.5m, nearest defensible <=25m on W. Idaho St, assumptive flagged. No duplicate GERS.
Anchor = footprint ring vertex-mean (-116.974008450, 44.246341800), never the NRHP point
(-116.97382147799999, 44.24624646400008).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 158°, front at low v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and plain dark sash/arch/Gothic windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/crosses as documented; lettering not modelled.

Heights eave 6.4 m / total 9.6 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.5, 0.28, 0.2, 1], roof [0.3, 0.27, 0.25, 1], accent (dark glazing) [0.13, 0.15, 0.17, 1], texture brick.
Gaps: Curved/beveled bays approximated as angled boxes; turret gazebo simplified to cylinder+cone on porch roof corner. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 judge fix

Stage-3 judge mean 2.90, footprint fit 3, footprintProblem unsure-match (merged recorded as too-big where applicable; cap stands, quality improved only). Brick lower / shingle upper split in distinct materials, curved porch corners, curved west bay and beveled east bay, enlarged gazebo turret with openings/rail, Palladian gable light, added rear/side openings. Match cap stands. Wall colour now renders via baseColorFactor over near-white texture; accent glazing [0.10, 0.14, 0.18]; plain sash, no X/star windows. Verified no-argument run writes candidate.gltf identical to rounds/stage-5.gltf.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in cache-tranche2-8. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; too-big/unsure-match (and merged/too-small) footprints capped honestly.

Scores: 3/3/3/2.5/3 = 2.90
Verdict: HELD
Largest discrepancy: Curved wraparound porch, beveled/curved bays and second-storey gazebo turret collapse to a straight porch and corner cone, and brick/shingle two-tone walls render uniform brick; chosen footprint is an assumptive reassignment (score 31.2, nearest rejected), capping fit.
footprintProblem: unsure-match

Final scores: 3/3.5/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Curved porch, gazebo turret and brick/shingle two-tone now read, but the huge hip roof and assumptive reassigned footprint cap the verdict.
footprintProblem: unsure-match
