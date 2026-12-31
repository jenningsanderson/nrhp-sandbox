---
nrhp_ref: '87002483'
name: Monjeau Lookout
state: new-mexico
county: lincoln
city: Villa Madonna
address: Lincoln National Forest
gers_id: 487c6252-f880-4c9e-946d-341297d7263c
overture_version: 1
status: finished
held_reason: null
lon: -105.73157895
lat: 33.43082113
eave_height_m: 5.2
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002483.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002483.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002483
sculpt: sculpt.py
anchor:
  lon: -105.73157895
  lat: 33.43082113
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fac8f7d6d16e5ac022b193b025b74040bef2c583d26e5ac0b16b7bbb25b740409a8f108ad26e5ac01d3c139a24b74040d66542ddd16e5ac02341029024b74040fac8f7d6d16e5ac022b193b025b74040
  bbox:
  - -105.7316003
  - 33.4308033
  - -105.7315576
  - 33.430839
publishable: true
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
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002483 — Monjeau Lookout

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

Stone lookout tower on rocky summit: battered rubble-stone tower, small glazed cab with shallow hipped/flat overhanging roof at top, stone chimney stack beside cab, small openings in tower walls, antenna mast. Text PDF not digitized (1-page notice); Photos PDF viewed (Figs 135-137).
Nomination availability: Text not digitized; Photos digitized and viewed.

## Match decision

Chosen GERS `487c6252-f880-4c9e-946d-341297d7263c` v1, score 42.0, dist 23.0 m,
area 14.5 m², name 'Monjeau Lookout', evidence ['dist 23.0m', "name-sim 1.00 'Monjeau Lookout'"].
Named 'Monjeau Lookout' score42 dist23, only candidate, 4x4m tower footprint.
Anchor = footprint ring vertex-mean (-105.73157895, 33.43082113), never the NRHP point
(-105.73180627699998, 33.43093715600003).
Footprint problem: none; cab/chimney within tower footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 4.02×3.99 m plan on footprint axes
   (u at 0.7°, front at -v), flat roof, eave 5.2 m / total 7.6 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: glazed cab, pyramid cab roof, stone chimney, antenna.

Heights: Tower eave 5.2/cab top 7.6m estimated from photos; no text dimensions (not digitized). Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Smooth beige block replaced by battered stacked stone masses with coursing bands and stone texture/factor; glazed cab as dark glass mass with pale mullion windows on all faces under overhanging hip roof; stone chimney, antenna, small tower openings.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Cab rebuilt as wood-trim frame with dark box glazing and corner posts (no pale panes); stone coursing bands sized to each battered tier in stone factor (no floating rings); tower openings as box openings.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
