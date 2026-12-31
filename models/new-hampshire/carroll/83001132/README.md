---
nrhp_ref: 83001132
name: Wakefield Public Library
state: new-hampshire
county: carroll
city: Wakefield
address: Mountain Laurel Rd.
gers_id: e1fee1a6-22cd-4a54-9fbb-8033e14c9577
overture_version: 2
status: finished
held_reason: null
lon: -71.02997132499999
lat: 43.5693986875
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001132.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001132.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001132
sculpt: sculpt.py
anchor:
  lon: -71.02997132499999
  lat: 43.5693986875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000acad3319e9c151c0f849ffdce1c84540d62945e1e9c151c0c701aa6ee4c845402234828debc151c03e0a325de3c845404c6e1459ebc151c00fa03ab1e2c84540fe5767c6ecc151c06f9406c8e1c84540da53724eecc151c09919ec3ce0c845408e7747c6eac151c06fdcbd37e1c845405ec598aaeac151c0104a4edce0c84540acad3319e9c151c0f849ffdce1c84540
  bbox:
  - -71.0300766
  - 43.5693432
  - -71.0298522
  - 43.5694712
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: ae25bf2c-0de0-415d-93f9-b3c1233f7b59
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001132 — Wakefield Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF page 1 viewed)

Wooden library, two-story main block facing street (east), 1.5-story rear wing, one-story privy/rear entry, brick vault behind connected by enclosed bridge; clapboard, granite foundation, truncated hip roof main, lower gable over shallow pedimented entry pavilion centre east facade, monumental fluted Composite pilasters at corners/pavilion, wide sillboard/watertable, first-story 1/1 windows with shutters and cornice trim, short double casements second story on moulded board, heavy box cornice modillions/dentils/pulvinated frieze pedimented over pavilion, tall brick chimney north slope, three-bay facade, double doors, granite steps; wing gable intersecting hip, plainer cornice, 6/6 sash. Photo 1 viewed: white, pedimented pavilion, dark shutters, hip roof.

## Match decision

confident reassignment: REJECTED top 1a95367b unnamed ML 296m2 at 3.9m (merged/oversize) and ad34622f Old Town Hall; chosen e1fee1a6 named Wakefield Public Library exact, 128m2, main-block+rear-wing shape matching Section 7 despite 33m NRHP point offset. Chosen GERS `e1fee1a6-22cd-4a54-9fbb-8033e14c9577` v2, score 32.0,
dist 33.0 m, area 128 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.02997132499999, 43.5693986875), never the NRHP point [-71.02959408599997, 43.56916085200004].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -66.1°),
   roof/tower massing per nomination (see sculpt.py comments for dimensions).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 6.8 m / total 9.2 m from nomination form,
stated dimensions where given, and photo proportion (see sculpt.py SPEC note).
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 83001132 Wakefield Public Library
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Connect brick vault via enclosed bridge (now detached dark box) and deepen pedimented pavilion
footprintProblem: none
Two-story main, truncated hip, pilasters, shutters, short upper casements and rear wing match photo/nomination.
Vault is a detached dark box; entry pavilion pediment is shallow.
Exact-name footprint reassignment justified despite point offset.
