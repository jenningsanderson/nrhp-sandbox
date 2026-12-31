---
nrhp_ref: 10000187
name: Newington Railroad Depot
state: new-hampshire
county: rockingham
city: Newington
address: Bloody Point Rd.
gers_id: 43ee84a6-3cc2-4e9c-9245-bf8220d778cc
overture_version: 2
status: finished
lon: -70.8211685125
lat: 43.1173640625
eave_height_m: 6.0
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000187.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000187.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000187
sculpt: sculpt.py
anchor:
  lon: -70.8211685125
  lat: 43.1173640625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000040d58d1c8eb451c0df58abd1068f4540f21da10b8fb451c0c6866ef6078f4540ceb74fd88fb451c0af78ea91068f454005300a278eb451c03f81c17f048f45409a7cb3cd8db451c0cef3f11a058f4540ed7daa0a8db451c01cabde2b048f45407d9752978cb451c00f875bf4048f454082f5c99b8db451c092a7f633068f454040d58d1c8eb451c0df58abd1068f4540
  bbox:
  - -70.8212796
  - 43.1173148
  - -70.821081
  - 43.1174305
publishable: true
held_reason: null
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000187 — Newington Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

1873 Newington Depot/Toll House: 2.5-story 5x2-bay side-gabled 32'6x20'5 plus 1-story 20x10'6 kitchen wing south end, brick foundation balloon frame clapboards cornerboards, steep asphalt gable boxed eaves no returns, 2 brick ridge chimneys corbelled caps, 2/2 sash plain enframements (boarded at nomination), west facade 2 entrances (main offcenter transom entablature, northern waiting-room), east rear entrance northern bay, wing doorways long elevations, 2 small elevated south wing windows, tall brick wing chimney pointed cap. Text+embedded photos (Photos PDF placeholder).

## Match decision

Identity: confident. Top 43ee84a6 score56.8 dist8.2m area83.4 name exact; main62+wing19.5=81.5m2 vs footprint83.4 - confident. Others >124m commercial rejected.
Chosen GERS `43ee84a6-3cc2-4e9c-9245-bf8220d778cc` v2, score 56.8, dist 8.2 m,
area 83.4 m². Anchor = footprint ring vertex-mean
(-70.8211685125, 43.1173640625), never the NRHP point (-70.82111122199996, 43.11724047900003).

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof forms per nomination (frame u at -40°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tower/belfry/dormers as documented.

Eave 6.0/total 9.3m steep 2.5-story gable from dims/photo form. Unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 10000187 Newington Railroad Depot
Judge agent: 30ed97ee-0195-41e3-abd5-bd66e1e0d86e (separate judge)
Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: West waiting-room door overlaps a lower window bay; shift doors/windows so the 5-bay rhythm and both entrances read cleanly, and add gable attic windows.
footprintProblem: none
2.5-story side-gabled main block plus 1-story south kitchen wing matches the documented 32'6x20'5 plus 20x10'6 dims and the 83.4 m2 footprint.
Five-bay long elevations with 2/2 sash rhythm, two ridge chimneys and tall wing chimney match the nomination.
Wing end small elevated windows and east rear entrance are included.
Door/window overlap on the west facade and blank gable ends are the main defects; neither breaks identity.
