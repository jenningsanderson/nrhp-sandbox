---
nrhp_ref: '86003080'
name: Stinson, J., Farm
state: delaware
county: new_castle
city: Newark
address: 750 Corner Ketch Rd.
gers_id: 0cffb920-646d-4f43-8ae5-a46da94f17e9
overture_version: 1
status: finished
lon: -75.73104073333333
lat: 39.74419626666667
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003080.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003080.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003080
anchor:
  lon: -75.73104073333333
  lat: 39.74419626666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000639813b4c9ee52c019ba23ad42df4340339875b5cbee52c033c0aa1f40df4340fe14223bcaee52c05846d9113ddf43408f99fa2fc6ee52c0492a53cc41df434052a68757c8ee52c0a1359ab745df4340630b410ecaee52c0e949f48d43df4340639813b4c9ee52c019ba23ad42df4340
  bbox:
  - -75.7311834
  - 39.7440512
  - -75.7308464
  - 39.7443151
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003080 — Stinson, J., Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Sec.7 + Photos 1 (dwelling, not modelled),2 (barn from east) viewed. Farm has barn+house+implement shed; matched building is the barn: 'circa 1810 stone and frame bank barn... frame upper level, sided with board and batten, over stone lower level uncoursed fieldstone... bridge house with projecting gable on northeast elevation... shed-roofed addition on both sides of bridge house... tripartite, three bays long by two deep... large double doors on bridge house... stable wall faces southwest.' Photo 2: weathered vertical boards, light metal gable roof, stone base.

Match decision: Top candidate chosen: score 107.9, dist 0.0 m, area 394.3 m2, point-in-footprint, Overture name 'J. Stinson Barn'. House candidate (292.0 m2, 23.7 m, 'J. Stinson House') is the other contributing building, not modelled (complex rule). Identity confident for barn.
Chosen GERS 0cffb920-646d-4f43-8ae5-a46da94f17e9 v1, score 107.9, dist 0.0 m,
area 394.3 m2, Overture height None, name 'J. Stinson Barn',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.71 'J. Stinson Barn'"]. NRHP point [-75.73086423399997, 39.744197824000025] (never the anchor).
Anchor = footprint ring vertex-mean (-75.73104073333333, 39.74419626666667), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form: Bi-level bank barn: stone stable level, board-and-batten upper, metal gable roof, NE bridge house with projecting gable + flanking shed additions, double doors.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (board), trim bands,
   porches/columns/chimneys/cupola as documented; lettering not modelled.

Heights: eave 7.0 m, total 10.2 m. Barn upper eave 7.0/ridge 10.2 m over 2.8 m stone stable level from Photo 2 proportions; no Overture height.
Uncertainties: Bridge-house/shed split on NE side inferred from footprint bulge + text; stable openings inferred; house/shed excluded.

## Stage 5 fix (2026-12-31)
Bridge house moved to centre of the NE footprint bulge (u 3.6–8.4, projecting to v 7.8, eave 7.0/ridge 9.0) with large double doors, gable loft window, framing battens and ramp abutment under the doors; shed-roofed additions now flank it on BOTH sides (west u 0.7–3.6, east u 8.4–12.2), each with one centred regular window. Render-checked from the NE (opposite) view: projecting gable, doors and both sheds read clearly; SW stable elevation unchanged. candidate.gltf = rounds/stage-5.gltf (cmp verified).

## Judge reviews

# Judge — 86003080 Stinson, J., Farm (New Castle NJ28, separate critical judge, did not sculpt)

Final scores: 3.5/3/3/3.5/3.5 = 3.3
Verdict: HELD
Largest discrepancy: Bridge house barely reads behind the dominant roof from the SW and its flanking shed additions are modelled only on one (east) side, not both sides as documented.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, no category <3, footprint >=3). Judged against cached nomination Text/Photos (cache-NC28) and candidate.gltf render (judge-scratch-NJ28 sheets; fresh renders for all but 86002917, whose cached render was used after renderer timeout). Flat renderer shows textured walls as tan with painter-sort triangles; materials judged from sculpt.py palette/texture, geometry from render + code. Separate critical judge NJ28, did not sculpt.

Justification: Massing: long bank barn, stone stable level, board upper level, metal gable roof and NE bridge house are present, but roof plane dominates and bridge projection is weak. Openings: stable doors/windows, loft windows and bridge double doors are regular but sparse and read as dark slits; NE shed windows inferred. Features: board-and-batten battens, sill band and bridge ramp abutment present; missing west flanking shed and large double-door emphasis. Materials: board texture, weathered brown wall and light metal roof [0.62,0.63,0.62] match Photo 2; stone level is plain trim colour, no stone texture. Footprint: point-in-footprint, Overture name 'J. Stinson Barn'; house correctly excluded, bridge/shed split inferred from footprint bulge.

Identity confidence: high for the barn — Overture name, point-in-footprint and bank-barn form converge; dwelling is a separate contributing building, correctly not modelled.

## Re-judge NR24 (stage-5, independent, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Stone stable level is plain cream trim with no uncoursed-fieldstone texture or quoins, and stable openings remain sparse/inferred.
footprintProblem: none

Candidate verified byte-identical to rounds/stage-5.gltf (cmp) and rendered fresh; compared with cache-NC28 nomination text/photos and prior JUDGE.md. Materials scored from sculpt.py palette/texture (board texture, wall [0.45,0.36,0.28], light metal roof [0.62,0.63,0.62]), not the flat render's beige walls. Stage-5 fixes the prior largest discrepancy: bridge house now projects at the NE bulge with large double doors and gable loft window, flanked by shed-roofed additions on BOTH sides each with a centred regular window; SW stable elevation unchanged, no regression in opening regularity. Massing/openings/features each rise from prior 3.5/3/3. Remaining defects are the untextured stone level, bridge/shed split inferred from the footprint bulge, and roof plane dominating the SW view.
Identity confidence: high — Overture name 'J. Stinson Barn', point-in-footprint, bank-barn form; dwelling correctly excluded.
