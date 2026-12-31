---
nrhp_ref: '79001562'
name: Atchison, Topeka, and Santa Fe Railroad Depot
state: new-mexico
county: valencia
city: Los Lunas
address: U.S. 85
gers_id: 8b7b6094-cb6e-4ce5-ab7d-071a805f54b5
overture_version: 1
status: finished
held_reason: null
lon: -106.7389232
lat: 34.79502027
eave_height_m: 3.8
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001562.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001562.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001562
sculpt: sculpt.py
anchor:
  lon: -106.7389232
  lat: 34.79502027
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c344285b49af5ac076c7bd54c7654140c82cd6cb4aaf5ac0641415bbc7654140f7dbe8ad4baf5ac0eca0b71dbf654140f2f33a3d4aaf5ac0931337b8be654140c344285b49af5ac076c7bd54c7654140
  bbox:
  - -106.7389941
  - 34.7948828
  - -106.7388523
  - 34.7951578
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

# 79001562 — Atchison, Topeka, and Santa Fe Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

1879 one-story frame AT&SF depot, board-and-batten siding painted yellow, shingled gable roof with wide eaves/braces, freight doors track+street sides and south end, waiting-room door street side center, double-hung windows, small bay window center track side (stationmaster office), waiting room north/office center/freight south; moved 1976. Photos 1-4 viewed.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `8b7b6094-cb6e-4ce5-ab7d-071a805f54b5` v1, score 21.8, dist 18.2 m,
area 242.6 m², name None, evidence ['dist 18.2m'].
Nearest dist18.2m score21.8, long 29.5x8.2m depot plan along US85 (road evidence); accepted under nearest<=25m with road match.
Anchor = footprint ring vertex-mean (-106.7389232, 34.79502027), never the NRHP point
(-106.73867022099995, 34.79515154000006).
Footprint problem: none; bay not distinct.

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.49×8.16 m plan on footprint axes
   (u at 80.4°, front at +u), gable_u roof, eave 3.8 m / total 5.9 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: trackside bay, eave braces, foundation.

Heights: Eave 3.8/total 5.9m from photos. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Blank beige walls corrected to yellow board-and-batten (wall factor + batten strips, clapboard); wide eaves with brace brackets; stationmaster bay with three windows, platform, freight doors track/street/south, waiting-room door, regular windows, gable sign panels.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Stationmaster bay enlarged/deepened with 1.8m box window on its face and side windows on the canted planes; roof overhang reduced (no shards/holes); freight doors widened with ledges; cream trim factor explicit against the yellow board-and-batten.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
