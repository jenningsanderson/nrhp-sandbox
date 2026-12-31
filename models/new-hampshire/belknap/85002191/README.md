---
nrhp_ref: 85002191
name: Belmont Public Library
state: new-hampshire
county: belknap
city: Belmont
address: Main St.
gers_id: 47c34cb2-e28d-44e2-b5b1-d189f6d0eed1
overture_version: 2
status: finished
held_reason: null
lon: -71.48216975
lat: 43.4432481
eave_height_m: 4.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002191.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002191.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002191
sculpt: sculpt.py
anchor:
  lon: -71.48216975
  lat: 43.4432481
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000066a208a9dbde51c0924149dcbeb845407102d369ddde51c06b16c330bbb84540122ee411dcde51c00c42d4d8b9b84540f08b4b55dade51c0346d5a84bdb8454066a208a9dbde51c0924149dcbeb84540
  bbox:
  - -71.482264
  - 43.4431716
  - -71.482076
  - 43.4433246
publishable: true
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
  sculptor_agent: ebad1fea-9c32-445c-a9c0-86fed5a1c00c
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002191 — Belmont Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: reassigned to named candidate; awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF photo 1 viewed)

1-story brick library, long SE facade to Main St, basement exposed at rear, 3-bay front with central semicircular-arched entry (sidelights, fanlight) behind pedimented portico on 4 tapered columns, large 15/15 sash side windows with panels + iron balconets, slate gable roof, wide projecting brick chimneys centered on both gable ends flanked by tall 6/6 windows, rear 3 large windows + 6-bay basement + small entry porch. Photo 1 (SE front) viewed.

## Match decision

REASSIGNED confident: rejected top 242d1b86 (11.3m, unnamed, NE of point across Main/Mill); chosen 47c34cb2 named 'Belmont Library', name-sim0.81, class library, 120.1m2 15.1x8.0m rectangle with long SE facade axis NE-SW matching nomination, 33.2m from offset NRHP point.
Chosen GERS `47c34cb2-e28d-44e2-b5b1-d189f6d0eed1` v2, score 27.1, dist 33.2 m, area 120.1 m².
Anchor = footprint ring vertex-mean (-71.482169750, 43.443248100), never the NRHP point (-71.48211392699994, 43.44362322400008).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at -125°, front at +v).
2. Openings/features: doors/windows/bays per Section 7 and photo 1.
3. Refinement: bands/cornices, chimneys, columns/porch/steps, clocks/spires as documented; lettering not modelled.

Heights eave 4.2 m / total 7.4 m from nomination form and photo proportion.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 85002191 Belmont Public Library
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Open portico recess behind four tapered columns instead of solid block with arched window.
footprintProblem: none
One-story brick gable library with end chimneys matches named Belmont Library rectangle and photo.
Three-bay front, large side sash, rear windows/basement openings are regular.
Columns, pediment, balconets and steps present; fanlight/sidelights merged into arch.
Reassigned named footprint is convincing; footprint 4.
