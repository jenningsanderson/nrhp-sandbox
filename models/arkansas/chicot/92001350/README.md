---
nrhp_ref: '92001350'
name: American Legion Post No. 127 Building
state: arkansas
county: chicot
city: Eudora
address: Jct. of Cherry and Armstrong Sts., NE corner
gers_id: e0b7df0b-012a-40e1-b369-4eb16636eb5c
overture_version: 2
status: finished
held_reason: null
lon: -91.26386502
lat: 33.11039978
eave_height_m: 3.9
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001350.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001350.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001350
sculpt: sculpt.py
anchor:
  lon: -91.26386502
  lat: 33.11039978
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000aad72d02e3d056c007962364208e404033ef82d2e1d056c0558f8f71208e4040b08394e9e1d056c0feee1d35268e4040144031b2e4d056c07b3e1416268e4040fccf5092e4d056c09d75d7231e8e4040d95bcaf9e2d056c068ec4b361e8e4040aad72d02e3d056c007962364208e4040
  bbox:
  - -91.2639585
  - 33.1102948
  - -91.2637831
  - 33.110541
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001350 — American Legion Post No. 127 Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Nomination Text PDF read (Section 7); Photos PDF is a placeholder / not
separately digitized, so no photo claims are made beyond the text description.
1934 WPA Rustic single-story vertical wood-log institutional building, T-plan with principal gable section running north-south and T extending east near center, asphalt shingle roof, cast-concrete foundation, three chimneys (exterior stone on east and west elevations, brick on north slope of east projecting gable), south front gable end with central double-leaf entrance under gable porch on two log posts, stuccoed pediment with three louvered vents, paired 3/1 sash flanking, east gable end three pair of near-square 3/1 windows around sloping stone chimney, exposed rafters at cornice.

## Match decision

Chosen score 90.0 point-in-footprint, area 375.1m2 (16.4x27.2m T outline), margin 90; modelled 9m-wide main N-S section + east cross wing within outline.
Chosen GERS `e0b7df0b-012a-40e1-b369-4eb16636eb5c` v2, candidate score 90.0,
dist 0.0 m from its source record point, area 375.1 m²,
sources OpenStreetMap, Microsoft ML Buildings. Anchor = footprint ring vertex-mean
(-91.26386502, 33.11039978), never the NRHP point [-91.26391424099995, 33.11038167400005].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 9×26.6 m
   on footprint axes (u at 180°, front at +v), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7.
3. Refinement: bands/cornices, chimneys, porch/tower/sign bands as documented;
   lettering not modelled.

Heights eave 3.9 m / total 6.5 m from nomination form and
story count. Wall [0.45, 0.34, 0.24, 1], roof [0.34, 0.32, 0.3, 1], accent [0.72, 0.68, 0.6, 1],
texture board. Gaps/inference are flagged in held_reason, the match
decision and the evidence paragraph; unseen elevations follow the documented
rhythm. Mapillary not used except where noted in evidence.

## Judge reviews

# Judge review — 92001350 (Chicot County, Arkansas)

Independent judge (separate agent, not the sculptor), tranche ar-chicot-judge.
Evidence: nomination Section 7 from sculptor cache `cache-chicot/92001350-Text.txt`
(Photos PDF is a placeholder/not separately digitized),
README/sculpt.py evidence summary, and render of `candidate.gltf`
(`pipeline/render_gltf_png.py`). Note: the render shows wall material as a
default tan because the wall colour is carried by texture, so materials are
scored from the documented palette/texture, not the render tint.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 4/3/4/3/4 = 3.6
Verdict: PASS
Largest discrepancy: documented paired 3/1 windows are simplified to single windows, including the three pairs around the east stone chimney
footprintProblem: none

## Critique

T-plan single-story massing with north-south main gable and east cross wing, south gable front with central double entrance under a log-post gable porch, three louvered pediment vents, exposed-rafter brackets and three chimneys (two exterior stone, one brick on the east slope) follow Section 7. Brown board texture only approximates vertical wood logs, and stone chimneys are plain boxes. Footprint T outline fits well.

## Regression / detail check

Window regularity: regular rhythm, but pairing is lost. Silhouette: chimneys/porch/vents correct, no invented dormer/signage.
