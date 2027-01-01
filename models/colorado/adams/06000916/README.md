---
nrhp_ref: 06000916
name: Adams County Courthouse
state: colorado
county: adams
city: Brighton
address: 22 S 4th Ave.
gers_id: 69b7ce8c-b8b6-4d03-8b4a-1db134cb9d69
overture_version: 2
status: finished
held_reason: null
lon: -104.81772153333333
lat: 39.986400655555556
eave_height_m: 9.2
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000916.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000916.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000916
sculpt: sculpt.py
anchor:
  lon: -104.81772153333333
  lat: 39.986400655555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000f55613fa4f345ac0a07719b446fe43406e403a2b58345ac059dfc0e446fe4340143df03158345ac0ad73c23a44fe43400e94258458345ac0d7f26f3c44fe43407ff0468b58345ac0325e4e6441fe4340f1c2312658345ac0731fca6141fe4340cd5f7c2c58345ac0b6d210fa3efe4340adbeba2a50345ac0922a40ca3efe4340e94c350e50345ac0fe6a69c93efe4340f55613fa4f345ac0a07719b446fe4340
  bbox:
  - -104.8179043
  - 39.9862911
  - -104.8173814
  - 39.9865385
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000916 — Adams County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF in cache)

Two-story flat-roof Classical Revival courthouse, rectangular east-west plan. Raised basement green glazed brick, upper stories red pressed brick, red sandstone base band, white frieze and cornice. West primary entrance pedimented portico on four massive Tuscan columns on green-brick pedestals, ten steps, balconet and glass-block window above, four brick pilasters west facade. One-over-one sash with transoms, stone sills/lintels, recessed brick panels between floors.

## Match decision

Point-in + name Historical Former Brighton City Hall, score 90.0.
Chosen GERS `69b7ce8c-b8b6-4d03-8b4a-1db134cb9d69` v2, score 90.0, dist 0.0 m,
area 1158 m², sources OpenStreetMap, Microsoft ML Buildings, Overture height 8.604315757751465.
Anchor = footprint ring vertex-mean (-104.81772153333333, 39.986400655555556), never the NRHP point [-104.81763761599996, 39.98635905500004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 44.3×26.7 m block (u at -0.9°, front W), 2-story flat-roof block + west pedimented portico.
2. Openings/features: regular sash rows, central west door.
3. Refinement: green basement band, frieze/cornice, columns/pediment.

Heights eave 9.2 m / total 10.2 m — Eave 9.2m/total 10.2m; Overture 8.60m corroborates.
Gaps/inference: 1906 cupola/hip roof removed 1939, not modelled. Mapillary not used.

## Judge reviews

# Independent judge — adams/06000916

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/4/3/3/5 = 3.80
Verdict: PASS
Largest discrepancy: Portico columns/pediment and green-brick/red-brick contrast coarse; recessed panels/balconet suggested only.
footprintProblem: none
Pass bar: mean>=3.5, no category<3, footprint>=3.
