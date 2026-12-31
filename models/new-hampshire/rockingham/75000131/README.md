---
nrhp_ref: 75000131
name: Weeks House
state: new-hampshire
county: rockingham
city: Greenland
address: Weeks Ave. off NH 101
gers_id: 5bc05593-ddf4-4758-8e59-81384c80aabe
overture_version: 2
status: finished
lon: -70.8413862
lat: 43.03696255
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000131.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000131.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000131
sculpt: sculpt.py
anchor:
  lon: -70.8413862
  lat: 43.03696255
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bb4d1311d9b551c022307b7ebd8445407ed069ccdab551c04de9aa8aba84454067d9ee79d9b551c01e3d34e2b8844540a35698bed7b551c0f38304d6bb844540bb4d1311d9b551c022307b7ebd844540
  bbox:
  - -70.8414794
  - 43.0368922
  - -70.841293
  - 43.0370329
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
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

# 75000131 — Weeks House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

c.1710 two-story brick house, 5-bay facade, double-bay ends, square-pitch end-gable roof, central hall, two integral end chimneys (west smaller/square, east larger/rectangular), belt courses at 2nd-floor and attic gable levels, subtly asymmetric paired windows, segmental-arch first-floor openings, arched door with five lights above, 6/6 sash, small 4/2 gable windows adjoining chimneys. Photos: dark speckled brick, white shutters/trim, south front, west end.

## Match decision

confident reassignment by name: chosen 5bc05593 named 'Weeks Brick House' score44.6 area112.3 gabled house, 126.5m from NRHP point (point/address offset NE on Weeks Ave); REJECTED nearer d828e6a8 47.8m2 outbuilding-size and 08f7a172 177.5m2 unnamed complex near point - neither is the named brick house; exact-name + rectangular 13.2x8.7m plan converges with text. Flag point offset.
Chosen GERS `5bc05593-ddf4-4758-8e59-81384c80aabe` v2, score 44.6, dist 126.5 m, area 112.3 m².
Identity: confident (named, point offset flagged).
Anchor = footprint ring vertex-mean (-70.841386200, 43.036962550), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted blocks/roofs/tower per nomination (u at 49°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Materials/refinement: bands/cornices, chimneys, dormers, portico/steps,
   balustrade/lantern as documented; lettering not modelled.

Heights eave 6.4 m / total 9.6 m from nomination form/storeys and
photo proportion; no Overture height used.
Unseen elevations follow the documented rhythm; inference flagged above.

## Judge reviews

# Judge review — 75000131 Weeks House
Judge agent: 19617e68-2d07-4263-b3ad-713e4eb43603
Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: White shutters/trim contrast missing; add white shutter pairs and door surround to match photo
footprintProblem: none
Exact rectangular footprint, square-pitch end gable, subtly asymmetric 5-bay front with arched first-floor openings and offset door match Section 7.
Unequal integral end chimneys (west smaller, east larger), belt courses and small gable windows beside chimneys are correctly modelled.
Detail gap is surface only: white shutters and pale trim in photo are absent, back elevation regularised.
Named 'Weeks Brick House' reassignment is convincing despite 126.5 m NRHP-point offset, which is flagged.
