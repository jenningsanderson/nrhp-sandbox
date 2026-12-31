---
nrhp_ref: 82001876
name: Danville Meetinghouse
state: new-hampshire
county: rockingham
city: Danville
address: N. Main St.
gers_id: 8ae69028-bede-4aaf-9b43-879c39d46607
overture_version: 2
status: finished
lon: -71.1185098
lat: 42.93739574
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001876.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001876.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001876
sculpt: sculpt.py
anchor:
  lon: -71.1185098
  lat: 42.93739574
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007da367c496c751c09064fb35fe774540cbf8f71997c751c0860a69e8fa7745404f9e680d94c751c04a68812cfa774540af3374a293c751c0498a236afd7745407da367c496c751c09064fb35fe774540
  bbox:
  - -71.1185975
  - 42.9373222
  - -71.1183859
  - 42.9374454
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001876 — Danville Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

2.5-story framed meetinghouse 37x49ft, asphalt gable roof, fieldstone foundation, riven clapboards, entrances center east/south/west, south facade door with flat entablature on pilasters flanked by 2+2 windows 12/12 below 12/8 gallery, gable ends 3 gallery windows + attic window west, north 4 windows + tall central 16/16 pulpit window. Photo 1 viewed from cemetery.

## Match decision

Chosen 'Ye Olde Meeting House' 8ae69028 score49.4 dist8.5m 172.3m2 (37x49ft=168m2). Confident. Chosen GERS `8ae69028-bede-4aaf-9b43-879c39d46607` v2, score 49.4,
dist 8.5 m, area 172.3 m².
Anchor = footprint ring vertex-mean (-71.1185098, 42.93739574), never the NRHP point
(-71.11838304399998, 42.93724847100003).

## Model / stages / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -9.3°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, shutters/sign band as documented; lettering not modelled.

Heights eave 7.0 m / total 10.2 m from nomination form, story count and
photo proportion. Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 82001876 Danville Meetinghouse
Judge agent: 3934c402-ed37-4f85-840b-fc2da1bf8c3e
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Refine window caps/proportions and fieldstone foundation; no massing change needed.
footprintProblem: none
2.5-story gable meetinghouse proportions match 37x49ft nomination and photos, with no chimney, correctly.
South facade centre door flanked by 2+2 windows on both levels, gable-end doors/windows, west attic window and tall north pulpit window follow Section 7.
Door entablature/pilasters are present though simplified; window caps are minimal.
White riven clapboard, asphalt roof and dark foundation band are correct; footprint area matches nominated plan.
