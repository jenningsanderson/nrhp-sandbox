---
nrhp_ref: 97000505
name: Tuftonboro United Methodist Church
state: new-hampshire
county: carroll
city: Tuftonboro
address: N side of NH 171, E of jct. with Durgan Rd.
gers_id: 11d1d1b2-7088-4d25-9800-5d9e29e1f375
overture_version: 4
status: finished
lon: -71.2206354
lat: 43.6958615
eave_height_m: 6.8
total_height_m: 20.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000505.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000505.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000505
sculpt: sculpt.py
anchor:
  lon: -71.2206354
  lat: 43.6958615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000007acd06f41dce51c0e973ffa215d945404fecfc361fce51c091aa37b412d94540c6d743a01fce51c0443b021313d9454060c4e34721ce51c08d2782380fd94540cc3bf3171fce51c04de207420dd945405d305d2d1cce51c05bbf4f0b14d945407acd06f41dce51c0e973ffa215d94540
  bbox:
  - -71.2207813
  - 43.6957171
  - -71.2204698
  - 43.6959728
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 8e4cb58c-b398-451e-819e-f6673c7b709e
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000505 — Tuftonboro United Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

Greek Revival church c1853, tall gable main block SW front 2-story, sides 1-story tall, granite foundation clapboard paneled pilasters heavy box cornice returns, asphalt roof, 2 stucco chimneys rear slopes; 3-bay front two entries pilasters/sidelights pseudo-pedimental cornices, three 6/6 second windows shutters; sides three tall 12/12; two-stage belfry astride front ridge, octagonal metal spire globe/weathervane; 1-story rear wing offset. Photo 1 viewed.

## Match decision

Chosen 11d1d1b2 score90 point-in-footprint 313.1m2 main+rear wing L shape; confident.
Chosen GERS `11d1d1b2-7088-4d25-9800-5d9e29e1f375` v4, score 90.0, dist 0.0 m,
area 313.1 m², sources Microsoft ML Buildings. Identity: confident.
Anchor = footprint ring vertex-mean (-71.2206354, 43.6958615), never the NRHP point
(-71.22065685899997, 43.69580040200003).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -31.6°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/veranda/steps, signs as
   documented; lettering not modelled.

Heights eave 6.8 m / total 20.0 m. Main eave 6.8m/ridge 10.5m; total 20.0m incl octagonal spire, photo proportion.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 97000505 Tuftonboro United Methodist Church
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Fenestrate rear wing and add entry pilasters/pseudo-pedimental cornices
footprintProblem: none
Greek Revival church, two entries, three upper windows, tall side windows, two-stage belfry and octagonal spire match photo.
Rear wing is a large blank block; stucco chimneys rendered as trim.
Point-in-footprint identity confident; spire/globe silhouette correct, not a finial substitute.
