---
nrhp_ref: '83001376'
name: Kenton Post Office
state: delaware
county: kent
city: Kenton
address: Main St.
gers_id: 3c085201-1cdc-4f1e-80ba-cb6f5f3df60e
overture_version: 1
status: held
lon: -75.66490329999999
lat: 39.22710284
eave_height_m: 6.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001376.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001376.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001376
anchor:
  lon: -75.66490329999999
  lat: 39.22710284
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f33ae2908dea52c091065cfc129d434069519fe48eea52c01b947a60119d4340f9f719178eea52c0229fa1c90f9d434082e15cc38cea52c00352ac64119d4340f33ae2908dea52c091065cfc129d4340
  bbox:
  - -75.6649715
  - 39.2270443
  - -75.6648415
  - 39.2271419
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001376 — Kenton Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text K-1644: built 1881 frame store/dwelling, 'narrow 3-bay, center-hall, 2-story', Italianate, roof brackets, 2-over-2 windows, corner boards, projecting bay window on facade original, full-facade pent eave replacing 1-bay porch, 2-story plainer rear wing, brick foundations, very slight roof pitch, standing-seam tin roofs. Photo view from northeast: 3-bay facade with bay window, pent eave, bracketed cornice, lower rear wing extending back.

MATCH: TOP candidate chosen: exact name 'Kenton Post Office', score 60.1, dist 29.9 m, area 60.7 m2. Identity high (name+west side of Main St south of Commerce).
Chosen: 3c085201-1cdc-4f1e-80ba-cb6f5f3df60e v1, score 60.1, dist 29.9 m, area 60.7 m2, Overture height None, name Kenton Post Office, sources ['OpenStreetMap'], evidence ["name-sim 1.00 'Kenton Post Office'", 'road-name in building name']. NRHP point [-75.66452714299999, 39.227204863000054] (never the anchor).
Anchor = primary footprint ring vertex-mean (-75.66490329999999, 39.22710284), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands, cornices/chimneys/porches/dormers as documented.

Heights: eave 6.2 m, total 7.4 m. Eave 6.2/hip top 7.4 m from 2-story photo proportions and 'very slight pitch'; no Overture height.
Unseen elevations follow the documented bay rhythm; inferred splits are labelled in the sculpt.py docstring. Footprint problem: named footprint is only 8.9x6.8 m and appears to compress main block+rear wing (photo depth is longer); split inferred, wing depth compressed.

## Stage 5 fix (judge HELD, largest discrepancy: hip roof)

Main roof changed from hip to gable with ridge parallel to the facade and gable ends on the side elevations, per photo (roof plane over facade, triangular side gable); small attic window added centred in each gable triangle. Photographed side elevation corrected: main side blank above with one ground window, rear-wing windows narrowed to 0.75 m; undocumented chimney removed. Candidate 96,590 bytes / 608 triangles; render shows side gable + attic window and blank upper side wall. `rounds/stage-5.gltf` byte-identical to candidate.

## Judge reviews

# Judge — 83001376

Final scores: 2.5/3.5/3.0/3.5/2.5 = 3.0
Verdict: HELD
Largest discrepancy: Main roof modelled as a hip; photo shows a gable with ridge running front-to-back and a gable-end attic window on the side elevation.
footprintProblem: too-small

Identity: confident — exact Overture name 'Kenton Post Office', west side of Main St.; footprint identity is right but too small for main block plus rear wing.
Massing/roof 2.5: 2-story main + lower rear wing present, but hip roof contradicts the photographed gable (ridge front-to-back, triangular side gable with small attic window, which is missing) and depth is compressed into the 8.9x6.8 m footprint. Openings/bays 3.5: 3-bay facade, centre door, projecting bay window and upper 2/2 rhythm correct; side windows are regularised/invented and too large. Features 3.0: full-facade pent eave, brackets and corner boards present; chimney is undocumented and the bay/pent read weakly in render. Materials/color 3.5: pale clapboard and grey standing-seam tin plausible. Footprint fit 2.5: named footprint compresses main+wing; split inferred. Regression/detail: no irregular-window regression, but silhouette detail (gable vs hip) fails.

Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with cached NPS nomination text/photos.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Named footprint still compresses main block plus rear wing into 8.9x6.8 m, so total depth is far shorter relative to facade width than in the northeast photo.
footprintProblem: too-small
Justification: Stage-5 fix verified (candidate.gltf byte-identical to rounds/stage-5.gltf): hip replaced by gable with ridge parallel to facade, triangular side gable with centred attic window matching photo, photographed side blank above with one ground window, wing windows narrowed, undocumented chimney removed. Massing/roof 3.5 (correct gable/pent-eave sequence, proportions compressed), openings/bays 3.5 (3-bay facade, centre door, projecting bay, side/wing rhythm regular, no irregular-window regression), features 3.5 (pent eave, brackets, corner boards), materials/color 3.5 (pale clapboard, grey tin). Footprint fit 2.5 caps the verdict: identity is high (exact Overture name 'Kenton Post Office'), but the footprint itself is too small for the photographed depth, so the pass bar (footprint >=3, mean >=3.5) is not met.
