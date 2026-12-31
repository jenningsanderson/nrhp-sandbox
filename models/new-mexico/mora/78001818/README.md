---
nrhp_ref: '78001818'
name: Cassidy Mill
state: new-mexico
county: mora
city: Cleveland
address: SE of Cleveland off NM 3
gers_id: 5b6d79cc-fb2f-44ec-bb85-d9574eefa6bb
overture_version: 4
status: finished
held_reason: null
lon: -105.35867052
lat: 35.98570203
eave_height_m: 7.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001818.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001818.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001818
sculpt: sculpt.py
anchor:
  lon: -105.35867052
  lat: 35.98570203
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fbcff5d8f1565ac0a3f3d02d2afe4140f90505eff5565ac07df1a0342ffe4140ed54af11f7565ac06ca68cc92cfe414024bf34fbf2565ac0276893c327fe4140fbcff5d8f1565ac0a3f3d02d2afe4140
  bbox:
  - -105.3588299
  - 35.9855885
  - -105.3585112
  - 35.9858156
publishable: true
footprint_problem: too-small
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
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

# 78001818 — Cassidy Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

1877 three-story adobe mill 87'4x32'8 plus 16x30ft NE room, stone foundation/basement, corrugated metal roof with wooden gables, west grainery one floor / east three-level milling section, windows in gables and east/south walls, 22ft covered porch central SW wall, 18'6 overshot waterwheel at east end. Photos viewed (east gable + wheel, south elevation).
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `5b6d79cc-fb2f-44ec-bb85-d9574eefa6bb` v4, score 90.0, dist 0.0 m,
area 296.3 m², name None, evidence ['point-in-footprint', 'dist 0.0m'].
Point-in-footprint score90; 28.2x10.3m matches documented 26.6x10.0m plan.
Anchor = footprint ring vertex-mean (-105.35867052, 35.98570203), never the NRHP point
(-105.35865369399994, 35.98572272200005).
Footprint problem: NE room/lean-to not distinct in footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.22×10.29 m plan on footprint axes
   (u at -37.0°, front at -v), gable_u roof, eave 7.6 m / total 10.6 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: stone basement, porch, waterwheel approximation at east end.

Heights: Eave 7.6/total 10.6m from three-story mill section + photos. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Stepped west grainery (eave 3.8/ridge 6.2) vs east three-level mill (7.6/10.6) replaces uniform tall gable; vertical 5.64m overshot waterwheel (rim, 8 spokes, hub, supports) at east gable replaces flat ground disc; NE room + lean-to rafters added; porch on posts; stone basement band; dark wood openings.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Waterwheel rebuilt continuous (24 rim segments, paddles, dense spokes) over the dotted stage-5 wheel; NE room enlarged to documented scale with window; lean-to deepened; wooden gable ends in trim, corrugated roof lightened so it no longer dominates; box openings throughout.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
