---
nrhp_ref: '93000994'
name: Idaho State University Administration Building
state: idaho
county: bannock
city: Pocatello
address: 919 S. 8th St., Bldg. No. 10, Idaho State University
gers_id: d04fe591-24ea-4576-ae85-6275df15f748
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.43368649375
lat: 42.86185455625
eave_height_m: 11.0
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000994.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000994.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000994
sculpt: sculpt.py
anchor:
  lon: -112.43368649375
  lat: 42.86185455625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000002cfd3a26c11b5cc02ef87eb4496e45409f3a5629bd1b5cc08445459c4e6e4540dad9a1abbe1b5cc0f4f4b63e516e454010f0ff3ebe1b5cc065f217c4516e4540631c6d66be1b5cc0a60fb809526e4540fe5360b7be1b5cc053c9a596526e454063d75130be1b5cc070f6bd3c536e4540033c0e28c01b5cc051ffb4ac566e454079df9d21c11b5cc08718af79556e45403da70f13c31b5cc06d2695df586e45407c9e9a26c71b5cc0e72620dc536e454083a9c18fc51b5cc077499c15516e4540478e7406c61b5cc04e12a683506e45401e5a1aaec41b5cc0737e2f2a4e6e4540074c9649c31b5cc07a75e9ba4b6e45407ff55db6c21b5cc07a5b446f4c6e45402cfd3a26c11b5cc02ef87eb4496e4540
  bbox:
  - -112.4340302
  - 42.8616243
  - -112.4334205
  - 42.8620872
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000994 — Idaho State University Administration Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1939 Art Deco Administration Building, two-story + raised basement, ~85x150 ft, symmetrical facade outset entry bay flanked wings, buff brick veneer, zigzag setbacks/outset piers triangular caps terra-cotta ornament, multiple-pane steel sash (modelled plain dark), bronze entry doors, flat asphalt roof, second-story verandas. Photos aerial/front: stepped piers, central taller bay.

## Match decision

Point-in-footprint d04fe591 score90 name Administration, 35.9x45.5m incl. verandas; historic block inset u-13..13 v-20..20.
Candidate score 90.0, dist 0.0m, area 1363.7m2, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-112.43368649375, 42.86185455625), never the NRHP point [-112.43360647199995, 42.86190373200003].
Duplicate GERS: none in this tranche for this footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 39.8deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers/crosses
   as documented; lettering not modelled.

Heights eave 11.0 m / total 12.4 m from nomination stories/dimensions and photo proportion.
Wall [0.72, 0.6, 0.44, 1], roof [0.42, 0.4, 0.38, 1], accent [0.82, 0.74, 0.6, 1], texture brick — documented material colours.
Gaps: unseen elevations plain from footprint/text; B&W photos do not document paint colour where
nomination is silent. Mapillary not used — NPS/SHPO text/photos were sufficient.

Stage-5 fix (judge defects): plain dark accent sash/picture/arch openings via local seated-box helpers (outward from model centre, no X/star fan muntins), roof-coloured flat roof, outset piers with triangular caps and terra-cotta strips, stepped zigzag central setbacks, second-storey verandas with rails/columns, symmetrical tall steel sash between piers. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

# Independent judge — stage-3 — 93000994 Idaho State University Administration Building

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 rotations (azimuth 45/135/225/315) and compared with cache-tranche2-7 nomination Section 7 text and Photos sheets (100000958: photos inside Text PDF, Photos PDF placeholder; 100011321: SHPO substitute, NPS placeholder). Wall colour judged from embedded texture average/sculpt palette. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see footprintProblem).

## Scores
- massing/roof: 2.5
- openings/bays: 2
- features: 2
- materials/color: 3.5
- footprint fit: 3
- mean: 2.60

## Verdict
HELD

## Largest discrepancy
Art Deco zigzag setbacks, outset piers with triangular caps, terra-cotta ornament, verandas and symmetrical wing fenestration missing; wings are blank buff slabs with sparse X windows and wall-colour flat roof.

## footprintProblem
merged — point-in-footprint incl. verandas (35.9x45.5 m), historic block inset; capped at 3

Central taller entry bay and buff-brick palette match front/aerial photos.

## Independent re-judge — stage-5

Method: independent re-judge (not sculptor); rendered `rounds/stage-5.gltf` in 4 rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text/photos in cache-tranche2-7 and README match record; regression-checked against prior stage-3 scores (mean 2.60). Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.

Final scores: 2.5/3/2.5/3.5/3 = 2.90
Verdict: HELD
Largest discrepancy: Art Deco zigzag setbacks, outset piers and verandas still missing; wings are plain buff slabs with narrow invented fenestration
footprintProblem: one-of-several
