---
nrhp_ref: '73001564'
name: Co-Operative Publishing Company Building
state: oklahoma
county: logan
city: Guthrie
address: Harrison Ave. and 2nd St.
gers_id: 399acef7-dd4b-4b30-a58c-3bed155d0ca0
overture_version: 1
status: finished
held_reason: null
lon: -97.425751
lat: 35.877727
eave_height_m: 11.5
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001564.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001564.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001564
sculpt: sculpt.py
anchor:
  lon: -97.425751
  lat: 35.877727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000800000069215c5c3e5b58c0c180142b59f04140a5dde8633e5b58c0f261516c60f041405049e70d415b58c0b7a5c46460f04140b56d1805415b58c062ac25d357f04140cdafe600415b58c0523937b753f0414057e47c563e5b58c0f935edbd53f041400a021a5b3e5b58c06e403a2b58f0414069215c5c3e5b58c0c180142b59f04140
  bbox:
  - -97.425846
  - 35.877555
  - -97.42568
  - 35.877943
publishable: true
footprint_problem: none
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73001564 — Co-Operative Publishing Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text+photos: three stories above full basement, 50x140ft brick, canted corner entry with balconies on fluted stone Doric columns each floor (STATE CAPITAL / ESTABLISHED 1889 lettering not modelled), onion-dome open tower with engaged turrets+dentil frieze over entry, east elevation three bays engaged brick columns stone turret caps, large display windows first floor, paired 1/1 windows upper, rusticated basement. Photos viewed.

## Match decision

Chosen GERS `399acef7-dd4b-4b30-a58c-3bed155d0ca0` v1, score 37.0, dist 3.0 m,
area 628 m², sources OpenStreetMap, evidence ['dist 3.0m'].
score 37.0 dist 3.0m; 42.8x14.8m extents match 50x140ft nomination dims exactly, margin small vs neighbouring Guthrie blocks. Anchor = footprint ring vertex-mean (-97.425751, 35.877727), never the NRHP point
(-97.42587498899996, 35.87754776600008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 42.8×14.8 m block at frame centre (-2.43, -1.06), u at -90°,
   front N, roof flat, eave 11.5 m / total 17.0 m.
2. Openings: 7 front bays, 3 side bays, floors [0, 3.8, 7.6], window (1.2, 2.0) m
   kind rect with storefronts, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.45, 0.26, 0.22, 1] roof [0.25, 0.24, 0.23, 1] accent [0.82, 0.78, 0.68, 1],
   texture brick.

Gaps/inference: corner tower at south-east end simplified; lettering omitted. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 73001564 Co-Operative Publishing Company Building
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: corner tower at south-east end simplified
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Text+photos: three stories above full basement, 50x140ft brick, canted corner entry with balconies on fluted stone Doric columns each floor (STATE CAPITAL / ESTABLISHED 1889 lettering not modelled), onion-dome open tower with engaged turrets+dentil frieze over entry, east elevation three bays engaged brick columns stone turret caps, large display windows first floor, paired 1/1 windows upper, rusticated basement. Pho Model: 1. Massing: footprint-rooted 42.8×14.8 m block at frame centre (-2.43, -1.06), u at -90°, front N, roof flat, eave 11.5 m / total 17.0 m. 2. Openings: 7 front bays, 3 side bays, floors [0, 3.8, 7.6], window (1.2, 2.0) m kind rect with storefronts, main door on front. 3. Refinement: documented porch/tower/dome/bands/chi Match: score 37.0, dist 3.0 m, area 628 m², sources OpenStreetMap, evidence ['dist 3.0m']. score 37.0 dist 3.0m; 42.8x14.8m extents match 50x140ft nomination dims exactly, margin small vs neighbouring Guthrie blocks. Anchor = footprint ring vertex-mean (-97.425751, 35.877727), never the NRHP point (-97.425 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 win calls, 16 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
