---
nrhp_ref: '16000406'
name: Steele, Herbert and Eliza, House
state: kansas
county: scott
city: Scott City
address: W. Scott Lake Dr.
gers_id: 40c22ac0-3559-46ce-9299-9a282406f666
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -100.91856419999999
lat: 38.673325750000004
eave_height_m: 5.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000406.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000406.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000406
sculpt: sculpt.py
anchor:
  lon: -100.91856419999999
  lat: 38.673325750000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ecf1e780c93a59c0ad05ac0b2e5643400ac67718c93a59c04634cbaf3056434075311702ca3a59c052c8df0731564340575d876aca3a59c0b999c0632e564340ecf1e780c93a59c0ad05ac0b2e564340
  bbox:
  - -100.9186045
  - 38.6732802
  - -100.9185239
  - 38.6733713
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: aafbf1bd-dfc5-4b64-93aa-00ec25b45383
  judge_agent: 8e371bab-1940-432c-9ce6-809441cb9e01
  fix_agent: e848a3b1-cd2c-4b5b-b193-53d2331f43e5
  rejudge_agent: 9c9cc10d-7b99-4eea-9c02-7da7dd4c0550
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000406 — Steele, Herbert and Eliza, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Ca.1894 two-level limestone house built into east-facing slope: west elevation one story, east two stories, square plan 30x30 ft, eaves 25 ft above grade at rear, wood-shingled deck-on-hip roof with boxed eaves, central brick chimney removed (cap at peak). Yellow-white limestone: lower random rubble with smooth coursed quoins, large canted water table, upper smooth-cut courses with two rough contrasting bands, protruding flat stone lintels. West main facade symmetrical four bays (window, historic 2-light door, modern slab door, window), centred shed-roof porch (now concrete slab, steel posts) sheltering both doors. North/south lower windows (north 2, south 3); east rear three bays each level with centre lower door. Springhouse 8 ft square 30 ft north and pond are separate contributing resources, not modelled. Photos embedded in Text PDF (historic west elevation, floor plans) viewed; Photos PDF is not-digitized placeholder PNG.

## Match decision

Chosen named 'Steele Home Museum' GERS score 103.5 point-in-footprint, dist 0.0 m, area 45.9 m2, name-sim 0.54, margin 103.5. Identity confident, BUT footprint is a 9.2x5.0 m rotated rectangle vs nomination 30x30 ft (9.1x9.1 m): west facade length correct, E-W depth about half. Flagged footprint too-small; model rooted in footprint with depth compressed, heights from nomination.
Chosen GERS `40c22ac0-3559-46ce-9299-9a282406f666` v1, score 103.5, dist 0.0 m, area 45.9 m².
Anchor = footprint ring vertex-mean (-100.91856419999999, 38.673325750000004), never the NRHP point (-100.91856999999999, 38.673331000000076).

## Model / stages / palette / heights

Frame u along west facade (76 deg from east, long footprint axis), v depth east. 1 Massing: stone block u -4.6..4.6, v -2.5..2.5, lower rubble level to 2.6 m + upper level to 5.2 m eave, deck-on-hip roof to 7.6 m (25 ft rear eave approx. allowing slope). 2 Openings: west four bays with two doors, east three bays x two levels, north/south lower windows. 3 Refinement: water-table + contrasting stone bands, quoin suggestion, shed porch on steel posts over west doors, chimney cap (no chimney, per nomination). Palette yellow-white limestone / weathered wood-shingle roof.

Heights eave 5.2 m / total 7.6 m. Eave 5.2m upper level above west grade; total 7.6m approx 25-ft rear eave-to-grade scale from nomination, deck-hip peak estimated from photos.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (round 2, `rounds/stage-5.gltf` = candidate): slope condition made legible with grade wedges/bank rising to west (one story above grade west, two stories east); contrasting stone bands lightened/thinned; west four-bay doors/windows enlarged and shed porch widened. Footprint depth remains compressed inside the 9.2x5.0 m footprint — square 30x30 ft plan was NOT stretched beyond footprint without coordinator approval, per judge. Regression vs stage-3: deck-hip/cap unchanged, no spurious chimney.

## Judge reviews

# Judge — 16000406 Steele, Herbert and Eliza, House (independent judge, 2026-12-31)

Scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: Footprint depth is about half the nomination 30x30 ft square plan (9.2x5.0 m footprint), compressing the house and deck-on-hip roof; slope condition (west one story / east two stories, 25 ft rear eave) is also not legible.
footprintProblem: too-small

Evidence: nomination Section 7 in cache-ks1-2 (16000406-Text.txt; Photos PDF not digitized, historic images in Text) + render-16000406.png. Yellow-white limestone, lower rubble/quoins/water table, upper smooth courses with two contrasting bands, west symmetrical four bays with two doors under centred shed porch, east three bays x two levels, deck-on-hip wood-shingle roof, chimney removed leaving cap.
Critique: deck-hip form, stone bands, porch and cap are coded and palette is correct limestone/wood shingle. Render bands read as overly dark heavy stripes obscuring openings; west four-bay rhythm and porch are not clear from render; no grade/slope differentiation. Identity confident (named, point-in-footprint, score 103.5) but footprint fit fails pass bar.
Regression/detail check: openings broadly regular, no spurious chimney (cap only, correct), no statue/spire confusion; added band complexity is evidence-based but too contrasty. Fix requires footprint/identity resolution or explicitly modelling square plan beyond footprint with coordinator approval — do not silently stretch.

## Re-judge stage-5 (independent re-judge, 2026-12-31)

Final scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: Footprint depth remains about half the nomination 30x30 ft square plan (9.2x5.0 m footprint), compressing the house and deck-on-hip roof; slope condition (west one story / east two stories) is still only weakly legible via small grade wedges.
footprintProblem: too-small

Critique: Stage-5 fix improves materials/features — contrasting stone bands lightened/thinned so they no longer read as heavy dark stripes, west four-bay doors/windows enlarged, shed porch widened, grade wedges added, deck-hip roof and peak cap (no chimney, correct) retained, yellow-white limestone palette correct. But the compressed depth was deliberately not stretched beyond the footprint pending coordinator approval, so footprint fit still fails the pass bar and the two-level slope massing does not read clearly in render. Identity itself is confident (named, point-in-footprint, score 103.5); springhouse/pond correctly not modelled.
Regression/detail check vs stage-3: no regression; openings remain regular, no spurious chimney/dormers/signage/statue, band complexity reduced toward evidence. Next step is coordinator decision on modelling the square plan beyond footprint, not another sculpt round.
