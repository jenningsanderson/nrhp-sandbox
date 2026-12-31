---
nrhp_ref: 80000289
name: Abbot House
state: new-hampshire
county: hillsborough
city: Nashua
address: 1 Abbott Sq.
gers_id: bf514ada-4aa4-4d38-836d-305212848e71
overture_version: 2
status: finished
held_reason: null
lon: -71.46830241
lat: 42.76605961
eave_height_m: 7.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000289.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000289.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000289
sculpt: sculpt.py
anchor:
  lon: -71.46830241
  lat: 42.76605961
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000aad216d7f8dd51c0e96a86af0a624540763b5684f6dd51c00c27c4b70b6245402856574ff7dd51c02e7b6d910f62454063e135f9f7dd51c0da20ee450f624540d4f59f90f8dd51c026b2c52412624540da6a20a7f9dd51c01bf09ea81162454081af8d1df9dd51c0523de30c0f624540c2b28817fadd51c09374289e0e6245401bfe8980f9dd51c09be1abc20b62454098f15b19f9dd51c0004bf8ef0b624540aad216d7f8dd51c0e96a86af0a624540
  bbox:
  - -71.4683894
  - 42.7659511
  - -71.4681712
  - 42.7661787
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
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

# 80000289 — Abbot House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story hipped-roof Federal house, brick east/west ends with integrated chimneys, clapboard elsewhere, five-bay facade, central portico four fluted Roman Doric columns + balustrade, matching roof balustrade, fanlight/sidelights, 6/6 sash with blinds and wide crowns; two-story clapboard L Greek Revival rear/north addition doubling mass, two ridge chimneys, east two-story porch four Doric columns. Photos front/side.

## Match decision

confident: score90 dist0 area242 point-in-footprint. Chosen GERS `bf514ada-4aa4-4d38-836d-305212848e71` v2, score 90.0,
dist 0.0 m, area 241.9 m². Anchor = footprint ring vertex-mean
(-71.46830241, 42.76605961), never the NRHP point [-71.46830168899999, 42.765986584000075].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at 7.0°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/columns/balustrade, tower/
   dormer/steps as documented; lettering not modelled.

Heights eave 7.0 m / total 9.8 m from nomination form and
photo proportion. Unseen elevations follow documented rhythm; gaps flagged in
match decision. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80000289 Abbot House
Judge agent: ed95268d-a095-4f70-9066-055bf6d286cd
Final scores: 4/4/3/3/4 = 3.6
Verdict: PASS
Largest discrepancy: Add the brick east/west ends with tall light integrated chimneys and black blinds/shutters; complete the roof balustrade.
footprintProblem: none

Hipped Federal main block, five-bay facade, central four-column portico with balustrade, rear Greek Revival addition and east two-story porch match photos and the point-in-footprint match.
All-white clapboard erases the documented brick ends; model chimneys are small dark accents versus tall light stacks in photos, and 6/6 sash lack blinds/wide crowns.
Roof balustrade is two floating rail runs rather than a matching perimeter, and fanlight/sidelights are a single arch, but massing/openings carry the identity.
