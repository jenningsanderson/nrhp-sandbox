---
nrhp_ref: 73000173
name: Shapley Town House
state: new-hampshire
county: rockingham
city: Portsmouth
address: 454-456 Court St.
gers_id: 51afea7c-491f-4d6f-800e-6a676381a8ce
overture_version: 2
status: finished
lon: -70.75331548181818
lat: 43.07683234545454
eave_height_m: 9.8
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000173.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000173.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000173
sculpt: sculpt.py
anchor:
  lon: -70.75331548181818
  lat: 43.07683234545454
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000540e773f38b051c0e503a7e3d689454043a6214f37b051c0e11e95acd4894540a3f611ae36b051c017dc6a31d38945403da4ce9236b051c0f38fbe49d3894540d8f5662f36b051c029a380a3d3894540de3f715b36b051c0d52e5c0cd4894540cd959c6e34b051c08d90cbc9d5894540201e2ede34b051c086cd5bd0d6894540af93fab234b051c0d9f9c8f7d6894540df8728cb35b051c0916fa58dd9894540f51c476238b051c0df5adc35d7894540540e773f38b051c0e503a7e3d6894540
  bbox:
  - -70.7534414
  - 43.0767576
  - -70.7532002
  - 43.0769517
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

# 73000173 — Shapley Town House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Evidence: NPS Text Section 7 + Photos viewed. c.1815 3-story hip-roofed brick double house, symmetrical 6-bay north front, entrances two center bays semi-elliptical fanlights, 6/6 sash lower two floors 3/3 third, marble sills/lintels east half wood west, hewn granite foundation, elaborate brick cornice/corbelling, brick firewall invisible, minor south rear appendages. Photo: chimneys near both ends of ridge, rear ell lower.

## Match decision

MATCH confident: top score35.9 dist4.1m area215m2 south side of Court St 15.1m 6-bay front; REJECTED 03f7557f Oracle House (named other, east) despite score35.2, and caac13ba/a0b58a15 north-side small houses. Chosen GERS `51afea7c-491f-4d6f-800e-6a676381a8ce` v2, score 35.9, dist 4.1 m, area 215.0 m².
Anchor = footprint ring vertex-mean (-70.75331548181818, 43.07683234545454), never the NRHP point [-70.75333971499998, 43.07696940900007].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof form per nomination and photo.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, portico/steps/pilasters as documented; lettering not modelled.

Eave 9.8/total 11.4m from 3-story form + photo proportion; Overture ML height 4.49m rejected as inconsistent with 3 stories/photo. Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 73000173 Shapley Town House
Judge agent: 19617e68-2d07-4263-b3ad-713e4eb43603
Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Side elevations miss the middle-floor windows and rear ell is near-blank; add second-floor side sash and ell fenestration
footprintProblem: none
3-story hip-roofed brick double house, symmetrical 6-bay front, twin centre arched entrances and end chimneys match text/photo well.
Window sizes step down by floor as documented (6/6 below, 3/3 third) and granite/cornice bands are present.
Regression/detail: Lf/Rt walls carry only floors 1 and 3, contradicting the photo's three-window side elevation; rear shed ell dominates with three back windows only.
Footprint blocks fill the chosen outline closely; identity rejection of Oracle House is convincing.
