---
nrhp_ref: '78000923'
name: Warren's Mill
state: delaware
county: sussex
city: Millsboro
address: NW of Millsboro on DE 326
gers_id: 4d3a001d-ae5c-44ca-8dfa-426fe004c606
overture_version: 2
status: held
lon: -75.3034820117647
lat: 38.593449029411765
eave_height_m: 4.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000923.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000923.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000923
anchor:
  lon: -75.3034820117647
  lat: 38.593449029411765
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000d434de0c6dd352c060a9d326f34b434070d1c9526bd352c0f5c4ce6ff34b4340823cbb7c6bd352c070500cdaf54b43406a172e066ad352c0e1f14817f64b43408ebffe356ad352c069119bd9f84b4340d599d6016bd352c027220db8f84b4340a0104b146bd352c0c85b53c5f94b4340cf328b506cd352c027367a90f94b43403a5cab3d6cd352c022c1f979f84b43404bdea5796cd352c028c6e86ff84b43401610ff556cd352c0a08cf161f64b434045d61a4a6dd352c0b8a0ad39f64b43409ec25b316dd352c0e85894c8f44b43408cb0f2156ed352c0beabd4a2f44b4340da7b4cff6dd352c05ad2f654f34b4340e671bd126dd352c0183f8d7bf34b4340d434de0c6dd352c060a9d326f34b4340
  bbox:
  - -75.3035941
  - 38.5933579
  - -75.3033462
  - 38.5935599
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 5923ecf2-f79a-4fa2-aba0-1371ed8d0b4f
  judge_agent: 3b75c547-7373-4b4e-a871-49ad33bd945d
  fix_agent: 577ac490-e169-4b79-9b9b-2ebabc4efd81
  rejudge_agent: c851b750-fdb6-4e8c-8062-801fa06c1f27
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000923 — Warren's Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Evidence: NPS Text Section 7 + Photos pp.1-16 viewed (exterior pp.1,3,5; rafters/turbine interior). Warren's Mill c.1910-18, head of Betts Pond on SR326: large rectangular frame structure, two full stories + basement on poured concrete, gambrel roof (only known gambrel mill in lower Delaware), clapboard, two large vertical-board doors on facade + one on end, rear upper double door + enclosed cellarway below, many irregular 6/6 windows front/rear, each end four 6/6 + two 6-pane stationary above, shed-roofed dormers in steep gambrel, composition shingle, exposed eaves, simple trim. South-end shed (frame, clapboard, gable) and rear perpendicular gambrel stable (vertical board below, clapboard above, two stalls + hay loft) included in nominated area.
MATCH: top candidate point-in-footprint score 90, 245 m2, class house; footprint is a merged complex (mill + shed + stable read into its two offset blocks), oversize vs mill alone. Neighbour houses e4387f72/8b9a24f6 rejected by distance. Identity assumptive; sub-volume split inferred. Anchor unverified.

Identity confidence: assumptive — point-in-footprint but merged mill/shed/stable complex, class house. Chosen GERS 4d3a001d-ae5c-44ca-8dfa-426fe004c606 v2,
score 90.0, dist 0.0 m, area 244.8 m2,
Overture height 3.9037647247314453, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None,
evidence ['point-in-footprint', 'dist 0.0m']. NRHP point [-75.30352527199994, 38.593441048000045] (never the anchor).
Anchor = footprint ring vertex-mean (-75.3034820117647, 38.593449029411765), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   cornices/buttresses/chimneys/dormers as documented; lettering not modelled.

Heights: eave 4.6 m, total 8.6 m. Mill eave 4.6/gambrel break 7.0/ridge 8.6 m from Photos pp.1,3,5 proportions (two full stories + basement, no attic); stable eave 3.4/ridge 6.2 m. Overture height 3.90 m below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage 5 fix round
Re-split sub-volumes inside the two offset footprint blocks: mill shortened
to u-9.3..-0.2 and stepped-back south-end shed placed u-0.2..4.3 inside the
south block (was protruding to u8.6); stable shifted east/widened to
u2.2..11.2 in the north block; slabs shrunk to match. Gambrel break made
more pronounced (inset 0.28, mill break 6.7 m); dormers rebuilt as clear
wide shed-roofed dormers proud of the steep slope, front and rear; shed
invented open front replaced with board door + loft/side windows; stable
vertical-board lower walls + trim break band; facade/rear openings, cellarway
and loading platforms re-registered to the shortened mill. Render checked vs
Photos pp.1,3,5. Merged-footprint ambiguity remains: NW lobe of the outline
is unmodelled and sub-volume split is still inferred.

## Judge reviews

# Judge — 78000923 Warren's Mill (independent, did not sculpt)

Final scores: 3/3/2.5/3.5/2.5 = 2.9
Verdict: HELD
Largest discrepancy: Sub-volume split misplaces the merged complex — model shed (u4.2..8.6) protrudes outside the footprint's south block and the stable is shifted west of the footprint's north block; re-split mill/shed/stable inside the two offset footprint blocks.
footprintProblem: merged

Identity: assumptive — point-in-footprint (score 90) but footprint is a merged mill+shed+stable complex, class house, 245 m2; mill identity plausible, sub-volume assignment inferred and partly contradicted by outline.
Massing/roof 3: gambrel mill + perpendicular gambrel stable + gable shed present, but gambrel breaks read as plain steep gables in render vs Photos pp.1,3,5; stable/shed proportions inferred.
Openings/bays 3: two facade board doors, end door, rear upper double door and end 4+2 windows follow text; facade window rhythm sparse/regularised vs irregular 6/6 in photos.
Features 2.5: shed dormers tiny and sunken in the steep gambrel (photos show clear shed-roofed dormers), cellarway/loading platforms token; shed open front invented.
Materials/color 3.5: weathered brown-grey clapboard, dark composition-shingle roof, concrete slabs fit text (render ignores wall texture); stable board/clapboard break only a thin band.
Footprint fit 2.5: footprint south block ends near u4.9/v-9 yet shed extends to u8.6; north block spans roughly u-0.5..11.8 while stable sits u1.5..9.5 — model spills/shifts within merged outline; anchor unverified.

## Re-Judge (independent, stage-5; did not sculpt or fix)
Re-Judge scores: 3.5/3.0/3.0/3.5/3.0 = 3.2
Verdict: HELD
Largest discrepancy: Merged mill+shed+stable footprint split is still inferred — NW lobe of the outline is unmodelled and sub-volume proportions/assignment remain approximate.
footprintProblem: merged

Stage-5 largely fixed the initial largest discrepancy: mill shortened to u-9.3..-0.2 with stepped-back shed u-0.2..4.3 inside the south block (no longer protruding to u8.6) and stable shifted east to u2.2..11.2 in the north block, slabs shrunk to match. Gambrel break is now pronounced and dormers are clear wide shed-roofed dormers proud of the steep slope, front and rear (Photos pp.1,3,5); stable vertical-board lower walls with trim break added. Remaining defects: shed board door contradicts the open shed bay visible in Photo p.1, stable gambrel reads near-plain gable in render, cellarway/loading platforms token, facade/end opening counts follow text (irregular 6/6, end 4+2) but render as shards. Massing 3.5, openings 3.0, features 3.0, materials 3.5 (weathered clapboard, dark shingle, concrete), footprint 3.0 (inside the two blocks now, but merged identity assumptive, NW lobe unmodelled, anchor unverified). Mean below the 3.5 bar. Fresh render of candidate.gltf (= rounds/stage-5.gltf) checked vs Photos pp.1,3,5.
