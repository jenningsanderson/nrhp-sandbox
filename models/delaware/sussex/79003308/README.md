---
nrhp_ref: '79003308'
name: Harmony Church
state: delaware
county: sussex
city: Millsboro
address: Rt. 24, E of CR 313
gers_id: 38425cf2-e6df-481c-b4a7-317bdf2db495
overture_version: 2
status: held
lon: -75.21872778
lat: 38.606057125
eave_height_m: 4.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003308.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003308.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003308
anchor:
  lon: -75.21872778
  lat: 38.606057125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000008446b071fdcd52c074942820924d43402ba226fafccd52c0f1113125924d4340675eb301fdcd52c0b4d9a216944d4340ae7da603fecd52c04f9e680d944d43407ef9090cfecd52c0d705723f964d43400c4ff92100ce52c078cf262c964d43400633011a00ce52c0d8254ffe934d4340b2a7d37000ce52c08527f4fa934d4340f4684f6e00ce52c0de72f563934d4340b8509e1e00ce52c032715067934d4340fa111a1c00ce52c0737a83d4924d4340ff27dab001ce52c0684293c4924d4340a01fa1c101ce52c0e3998697964d434028e66a7503ce52c018231285964d4340e1f1ed5d03ce52c0df92d222914d43408fd1f01c00ce52c0b6413745914d4340fa111a1c00ce52c03f9b0b12914d4340dd0143fbfdcd52c05c10db27914d434072c119fcfdcd52c0d9bbf550914d4340fba7c06efdcd52c0ebf8d456914d43408446b071fdcd52c074942820924d4340
  bbox:
  - -75.2189611
  - 38.6059897
  - -75.2185655
  - 38.6061582
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 29907a9d-62ce-437f-a64f-efed83edde55
  judge_agent: 3f2dda6c-67e9-472d-b7b3-71880cc23fa8
  fix_agent: a6101623-d42a-4164-a1d9-e0c98335a3d1
  rejudge_agent: 093491e1-f3a8-45a5-bf1b-c55741fe532b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003308 — Harmony Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge. Status held (unjudged).

## Evidence

Text Sec.7 (item 2): late-19th-c. Gothic church, 'wood frame building is covered with asbestos siding and rests on a rock-faced concrete block foundation. The gable front has a lancet window with Y-tracery. Entrance is through a two-story crenelated tower at the junction of the main block and a lower two-bay wing. The door and window above form a wide lancet opening. The windows along the east side are lancets... On the west side is what appears to be a more modern wing.' Photos PDF not digitized; photo embedded in Text PDF p.6 (view to west) viewed: white main block, dark steep gable, five lancets along the east elevation (main + lower wing), crenelated tower at SE junction.

## Match decision

Top candidate chosen: point-in-footprint, score 104.4, dist 0.0 m, area 444.5 m2, Overture name 'Marmony United Methodist Church' (apparent typo for Harmony). Footprint is merged: historic main block x-2.5..8.7/y-7.4..9.9, east tower+lower wing strip x8.8..14.0/y-6.5..2.7, and a large modern west wing/hall x-20..-2.5/y-7..11 (text's 'more modern wing', since enlarged). All three masses modelled, modern wing plain and flagged; anchor unverified.
Chosen GERS 38425cf2-e6df-481c-b4a7-317bdf2db495 v2, score 104.4, dist 0.0 m, area 444.5 m2, Overture height 2.8310978412628174, name 'Marmony United Methodist Church', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.58 'Marmony United Methodist Church'"]. NRHP point [-75.21864517799997, 38.60601274600003] (never the anchor). Anchor = footprint ring vertex-mean (-75.21872778, 38.606057125), unverified. No Mapillary used; NPS text/photo sufficient.

## Model / stages / heights

Historic main block eave 4.6/ridge 8.2 (ridge N-S), south gable-front Y-tracery lancet, east lancets; crenelated SE tower to 9.4 with wide lancet door+window; lower east two-bay wing eave 3.4; plain modern west hall eave 3.8/ridge 6.2 with sparse windows; concrete-block foundation band.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photo.
3. Materials/refinement: palette/texture (clapboard), trim bands, cornices/chimneys/dormers/porch as documented; lettering not modelled.

Heights: eave 4.6 m, total 9.4 m. Main eave 4.6/ridge 8.2 m, crenelated tower 9.4 m from Text p.6 photo proportions; Overture height 2.83 m rejected.

## Uncertainties

West modern hall form/windows are footprint-rooted inference (not in 1977 photo/text beyond 'more modern wing'); east lancet split between main (3) and wing (2) follows photo count of five; tower plan split from wing inferred from footprint notch.

## Stage-5 fix (2026-12-30)
Judge largest discrepancy addressed: modern west hall rebuilt as footprint-true L (south strip u-19.9..-2.5/v-7.0..-1.7 + NW block u-20.1..-11.1/v-1.7..11.0) instead of full 17.5x18 m rectangle overfilling the NE quadrant, lowered to eave 3.4/ridge 5.0 with clean gable roofs per leg; crenelated tower narrowed 5.2x5.7 -> 3.8 m square with merlons/door/lancet refitted, east wing lancets respaced to two regular bays. Regression check: historic main gable, five-lancet east rhythm and crenellated (not spire) silhouette retained. Render viewed: historic church/tower now read first, hall plain and subordinate. `rounds/stage-5.gltf` = candidate.

## Judge reviews

Final scores: 3.0/3.0/3.5/3.5/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Merged modern west hall dominates the historic church and its roof geometry is malformed/inset, dwarfing main block, tower and east wing.
footprintProblem: merged

Identity: high (point-in-footprint, Overture 'Marmony United Methodist Church'), but footprint explicitly merges historic church with enlarged modern wing. Justification: crenelated tower, wide lancet entrance, steep main gable, lower east wing, foundation band and pale siding/dark roof are present; tower is oversized, east lancet rhythm is sparse/clipped in render, and modern hall mass/roof overwhelm the NRHP building. Silhouette crenellation is correct, not a spire. Held for merged footprint and massing.

Judge: separate critical judge J6, did not sculpt. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Compared candidate render with cached nomination text/photos.

## Re-judge stage-5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.0/3.5/3.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: Merged modern west hall still dominates the historic church in plan and silhouette, even though its L-shaped roof is now clean and lowered.
footprintProblem: merged
Justification: Stage-5 fix verified in render/code — hall rebuilt as footprint-true L (south strip + NW block, eave 3.4/ridge 5.0) instead of overfilled rectangle with malformed inset roof, tower narrowed to 3.8 m square, east wing two regular lancet bays; massing improves 3.0→3.5. Regression check: steep main gable, crenelated (not spire) tower with wide lancet door+window, five-lancet east rhythm (3 main + 2 wing), foundation band and pale siding/dark roof retained; no regression. Openings stay 3.0 (east lancets partly clipped/sharded in render, hall windows sparse inference), features/materials 3.5. Footprint fit stays 2.5: footprint merges historic church with enlarged modern hall, so mean and footprint both below pass bar. Identity: high, point-in-footprint/Overture church name, merged footprint only.
