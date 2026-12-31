---
nrhp_ref: 80000274
name: White Meetinghouse
state: new-hampshire
county: carroll
city: Eaton Center
address: S of Eaton Center on Towle Hill Rd.
gers_id: a37b2bbd-d5cf-479a-9b57-226b6d15c987
overture_version: 1
status: finished
lon: -71.0748864
lat: 43.8585645
eave_height_m: 4.2
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000274.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000274.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000274
sculpt: sculpt.py
anchor:
  lon: -71.0748864
  lat: 43.8585645
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000097e71c97ccc451c04f0d8f58e6ed45403ee76ed7cbc451c07a98ac40e3ed45408d8d8a49c9c451c061f48189e4ed4540e68d3809cac451c0366964a1e7ed454097e71c97ccc451c04f0d8f58e6ed4540
  bbox:
  - -71.0749872
  - 43.8584977
  - -71.0747856
  - 43.8586313
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: e58e7eb5-c6f3-45f1-8f5e-e5ef7f3d3dd2
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000274 — White Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: assumptive identity_held; awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Rectangular framed gable meetinghouse, exterior chimney rear gable, fieldstone foundation, clapboard, corrugated metal roof, simplified Greek Revival; facade two 6-panel doorways sidelights, elevated central window, diamond louver in gable; sides 3 windows 16/12 with blinds, rear 2. Photos side+facade, white, metal roof, diamond louver, chimney rear.

## Match decision

Chosen a37b2bbd v1 score10.6 dist29.4m area146.9, 11.1x13.2m OSM rectangle nearest and meetinghouse-scale. Rejected fd07d989 222.5m2 ML duplicate overlapping south-east, larger/irregular. 25-50m band, nearest+size only, assumptive identity_held.
Anchor = footprint ring vertex-mean (-71.0748864, 43.8585645), never the NRHP point
(-71.07448719399997, 43.85872122200004). Identity: assumptive identity_held.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -71°, U -5.39..5.39, V -6.51..6.51), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   and material palette per evidence. Eave 4.2 m, total 7.2 m
   (tower/cupola may exceed total where noted in sculpt.py).

## Judge reviews

# Judge review — 80000274 White Meetinghouse
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Make gable louver a true diamond and separate elevated central window from doors
footprintProblem: unsure-match
Two facade doorways, 3 side windows, rear exterior chimney and light corrugated-metal roof match photos.
Diamond louver is a disc; elevated central window overlaps door zone.
Nearest meetinghouse-scale rectangle accepted, but 29.4m assumptive identity keeps footprint at bar minimum.
