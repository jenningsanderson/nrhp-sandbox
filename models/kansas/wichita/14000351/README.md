---
nrhp_ref: '14000351'
name: Washington, William B. and Julia, House
state: kansas
county: wichita
city: Leoti
address: 112 N. 3rd St.
gers_id: 3ebcd2e2-1fb0-4978-9e88-857b207d11f1
overture_version: 4
status: finished
held_reason: null
lon: -101.36004545000002
lat: 38.4822665
eave_height_m: 5.9
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000351.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000351.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000351
sculpt: sculpt.py
anchor:
  lon: -101.36004545000002
  lat: 38.4822665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d7169e970a5759c094050253bc3d4340e28d716a0c5759c0a00fe03ebc3d43400cf6155a0c5759c05498adabb83d43400de8e0f4095759c0ef8a85c6b83d43402541b8020a5759c059912cbbbb3d43404e78ae940a5759c0b29476b4bb3d4340d7169e970a5759c094050253bc3d4340
  bbox:
  - -101.3601328
  - 38.4821982
  - -101.3599827
  - 38.4823097
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: aafbf1bd-dfc5-4b64-93aa-00ec25b45383
  judge_agent: 8aeb3918-cebe-450b-83a8-64b4b02f9ec3
  fix_agent: e848a3b1-cd2c-4b5b-b193-53d2331f43e5
  rejudge_agent: fc733223-fb15-443a-82ec-89ee56b0bb63
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14000351 — Washington, William B. and Julia, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1892 Queen Anne house, irregular footprint, horizontal massing, clapboards with fish-scale shingles in some gable ends, complex gable-and-hip asphalt-shingle roof, plain frieze, cornice returns, jigsaw gable trim, three small corbelled brick chimneys, concrete foundation. East front: one-story gable-front porch south third (open south/east, round classical columns on plinths, square-picket balusters, finial newels, pediment fish-scale gable, east steps, door on porch north wall) and two-story gable-front projecting bay north two-thirds (chamfered first-level corners with windows, central picture window, second-floor shallow bay, tripartite tall windows under fish-scale pediment). North side three bays with central projecting gable, diamond window in east section; south large centre gable; west rear narrow gable + 1940s shed-roof enclosed porch with 3/1 windows. Ceilings 9.5 ft + 7.5 ft. Colour photos embedded in Text PDF viewed: salmon/peach clapboard, sage-green trim/corner boards, dark brown roof, red brick chimneys. Photos PDF is 1 page (log).

## Match decision

Chosen GERS score 90.0 point-in-footprint, dist 0.0 m, area 148.2 m2, margin 88.7 over next (1.3). L-shaped footprint 13.1x12.3 m fits irregular Queen Anne plan; east projection = front bay/porch zone. Identity confident. Contributing outbuilding is separate and not in this footprint.
Chosen GERS `3ebcd2e2-1fb0-4978-9e88-857b207d11f1` v4, score 90.0, dist 0.0 m, area 148.2 m².
Anchor = footprint ring vertex-mean (-101.36004545000002, 38.4822665), never the NRHP point (-101.35999299999997, 38.48226500000004).

## Model / stages / palette / heights

1 Massing: two-story main block west (u -7.5..2.2, v -7.4..4.7) with hip roof, two-story east front bay (u 2.2..5.4, v -2.8..2.8) gable axis u, one-story SE porch zone and west rear enclosed-porch strip. 2 Openings: east tripartite/picture windows, porch door, north diamond + bay windows, south centre-gable windows, west rear porch 3/1 rhythm. 3 Refinement: porch columns/rails/steps, frieze bands, corner-board suggestion via bands, three brick chimneys. Palette salmon clapboard / sage trim / dark-brown shingles from colour photos.

Heights eave 5.9 m / total 8.6 m. Eave 5.9m from 9.5+7.5 ft ceilings + foundation/frieze; total 8.6m gable peak from photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (round 2, `rounds/stage-5.gltf` = candidate): north and south centre gables added flush with trim fish-scale pediments and jigsaw brackets; east bay chamfered first-level corners with corner windows, shallow second-floor bay carrying tripartite windows on its front, fish-scale east pediment; three chimneys now warm brown-red roof material (red brick, palette limit) not sage accent. Regression vs stage-3: porch/diamond window/massing unchanged.

## Judge reviews

# Judge review — 14000351

Scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: complex gable-and-hip Queen Anne roof is simplified to a plain main hip plus east bay gable (north/south centre gables, fish-scale pediments and jigsaw trim missing) and the three brick chimneys are sage-green accent instead of red brick
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3. Independent judge, stage-3 candidate.gltf render compared with nomination Section 7 and cached photos; sculpt.py not edited.

Evidence: Section 7 + embedded exterior photos (washex-montage) vs render-14000351. Two-story massing, east projecting bay, SE gable porch with columns/rails/steps, diamond north window and regular tall windows are present, but east tripartite upper windows do not read on the bay front in render, chamfered bay corners/shallow second-floor bay are absent, and rear enclosed porch is a plain strip. Salmon clapboard WALL=[0.88,0.68,0.55]/sage trim/dark-brown roof matches colour photos; chimney material is wrong. L-shaped footprint point-in-polygon score 90 fits irregular plan; contributing outbuilding correctly separate. Regression/detail: windows mostly regular, diamond window present, chimneys present but wrong colour/silhouette weight, no signage documented.

## Re-judge — stage-5 (independent)
Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Queen Anne detail remains simplified (jigsaw trim/fish-scale texture only suggested, east tripartite/chamfered bay reads weakly in render, rear enclosed porch plain strip)
footprintProblem: none

Order massing/openings/features/materials/footprint. Stage-5 render vs Section 7 + colour photos: north/south centre gables now flush with fish-scale pediments, east bay chamfered with shallow second-floor bay/tripartite windows, SE porch/diamond window retained, three chimneys now warm brown-red not sage. Salmon WALL=[0.88,0.68,0.55]/sage trim/dark-brown roof matches photos. L-shaped footprint score 90 fits irregular plan; outbuilding separate. Regression vs stage-3: porch/massing unchanged, windows regular, chimney silhouette/colour corrected, no signage invented.
