---
nrhp_ref: 83004090
name: Greenfield Meeting House
state: new-hampshire
county: hillsborough
city: Greenfield
address: Forest Rd.
gers_id: da3beadf-b856-4dde-b5d1-7c19c5a37e4e
overture_version: 3
status: finished
held_reason: null
lon: -71.871896075
lat: 42.9510732
eave_height_m: 7.4
total_height_m: 17.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004090.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004090.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004090
sculpt: sculpt.py
anchor:
  lon: -71.871896075
  lat: 42.9510732
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b55f88e6cbf751c0a97ddf64c0794540aef204c2cef751c086a7fc10c079454090211164cef751c0789ca223b9794540cd2e2988cbf751c09b728577b9794540b55f88e6cbf751c0a97ddf64c0794540
  bbox:
  - -71.8719945
  - 42.9509625
  - -71.8717976
  - 42.9511839
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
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

# 83004090 — Greenfield Meeting House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, text+photos)

Two-story white clapboard meeting house 42x68ft, gray slate gable roof, south facade two bays with two-tier six-panel doors, stained-glass windows above, 16/16 gable window; 12x12ft belfry tower inset from south facade, two-stage octagonal belfry 22ft above ridge, copper dome, weathervane, clocks S/E/W of tower base, louvered belfry openings; E/W sides four bays, 16/16 ground windows with black shutters, stained glass above; north circular stained window, rear shed, brick chimney. Photo 1 (S facade+E side) viewed.

## Match decision

Chosen da3beadf v3 score115 dist0 area330.1 name match. Rejected 0191e7d6 Greenfield Town Offices 70m.
Identity: confident: point-in-footprint, name-sim 1.00 'Greenfield Meeting House', score 115.
Anchor = primary footprint ring vertex-mean (-71.871896075, 42.951073200), never the NRHP point [-71.87192976699998, 42.95106054200005].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at 4.5°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, crosses/clocks as documented; lettering not modelled.

Heights eave 7.4 m / total 17.6 m from nomination form and photo proportion.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 83004090 Greenfield Meeting House
Judge agent: separate judge
Final scores: 4/4/4/4/5 = 4.20
Verdict: PASS
Largest discrepancy: Slim/raise two-stage octagonal belfry and copper dome; tower base currently squat.
footprintProblem: none
42x68ft two-story gable block and inset south tower match photo; rear shed included.
Two south doors/stained windows, four side bays, gable and circular north windows regular.
Clocks S/E/W, louvered belfry stages, dome/weathervane and chimney present.
White clapboard/gray slate correct. Name+point-in-footprint, confident.
Regression/detail: window regularity and silhouette details checked against NPS text/photos in render + sculpt.py; no signage modelled.
