---
nrhp_ref: '91000458'
name: Watlington, Benjamin, House
state: idaho
county: washington
city: Weiser
address: 206 W. Court St.
gers_id: e62ab3d5-5130-469e-b980-b598b5642fca
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.972048667
lat: 44.248205183
eave_height_m: 6.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000458.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000458.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000458
sculpt: sculpt.py
anchor:
  lon: -116.972048667
  lat: 44.248205183
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000d912a8b4343e5dc04230fd01c51f46405c4de83f353e5dc0a7c75b53c51f4640f7b589ee343e5dc0e8f86871c61f4640555c6622363e5dc0531fed24c71f464085f70b2c363e5dc0a6ef3504c71f4640310d1e01373e5dc0b2b15c80c71f464031694249373e5dc089f02f82c61f4640baf3c473363e5dc07d2e0906c61f46407e62ae56373e5dc001bd70e7c21f4640555c6622363e5dc09796ec33c21f46400202e7d6353e5dc07891ae3ec31f464080c7a64b353e5dc013fa4fedc21f4640d912a8b4343e5dc04230fd01c51f4640
  bbox:
  - -116.9721276
  - 44.2481141
  - -116.9719669
  - 44.2482758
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

# 91000458 — Watlington, Benjamin, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-3 independent judge HELD (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story Queen Anne wood-frame house NW corner West Court/Second, faces south, rock foundation, clapboard first story/shingles second/fishscale gables, upper wall flares, cross-gabled boxed cornices, one-story porch SE corner, oriel window east elevation with gable roof/wineglass base, enclosed porch NW corner, south main entrance oak door oval beveled glass/sidelights/transom, porch square posts (originally turned columns), one-over-one sash double-banked south both stories, triple-banked west, square attic lights, dentil belt course. Photos from south and east oriel.

## Match decision

Chosen candidate 0 score 32.5 dist 7.5m area 135.1m2: nearest <=25m on W. Court St, assumptive flagged, margin 10.5. Candidate 3 is Sommer house GERS, not claimed here. No duplicate chosen GERS.
Anchor = footprint ring vertex-mean (-116.972048667, 44.248205183), never the NRHP point
(-116.97206715099998, 44.24804669400004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 0°, front at low v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and plain dark sash/arch/Gothic windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/crosses as documented; lettering not modelled.

Heights eave 6.2 m / total 9.6 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.8, 0.74, 0.62, 1], roof [0.34, 0.31, 0.28, 1], accent (dark glazing) [0.13, 0.15, 0.17, 1], texture clapboard.
Gaps: Oriel approximated as projecting box with gable; fishscale/dentils simplified to bands. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 judge fix

Stage-3 judge mean 3.00, footprint fit 3, footprintProblem unsure-match (merged recorded as too-big where applicable; cap stands, quality improved only). Clapboard/shingle split with flare, fishscale (shingle-material) gables, diamond attic light, dentil belt, enlarged east oriel with wineglass base and side lights, enclosed NW porch, added rear/side openings. Match cap stands. Wall colour now renders via baseColorFactor over near-white texture; accent glazing [0.10, 0.14, 0.18]; plain sash, no X/star windows. Verified no-argument run writes candidate.gltf identical to rounds/stage-5.gltf.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in cache-tranche2-8. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; too-big/unsure-match (and merged/too-small) footprints capped honestly.

Scores: 3.5/3/2.5/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Cross-gabled massing and double-banked south windows read, but fishscale gables, diamond attic light, dentil belt and east oriel with wineglass base are simplified/absent; match is assumptive (score 32.5), capping fit.
footprintProblem: unsure-match

Final scores: 3.5/3.5/3.5/3/3 = 3.30
Verdict: HELD
Largest discrepancy: Oriel with wineglass base and double-banked windows now read, but fishscale/dentil detail is simplified and the match is assumptive.
footprintProblem: unsure-match
