---
nrhp_ref: '82000329'
name: Nampa and Meridian Irrigation District Office
state: idaho
county: canyon
city: Nampa
address: 1503 1st St., S.
gers_id: 89ceacea-155f-4bbb-ac36-e4551a7691ee
overture_version: 2
status: finished
held_reason: null
footprintProblem: none
identity_confidence: high
lon: -116.556631
lat: 43.576413
eave_height_m: 4.8
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000329.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000329.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000329
sculpt: sculpt.py
anchor:
  lon: -116.556631
  lat: 43.576413
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000037c1374d9f235dc04e0cc9c9c4c945406e50fbad9d235dc0e8dec325c7c9454013b70a62a0235dc0f1f09e03cbc94540dd274701a2235dc0581ea4a7c8c9454037c1374d9f235dc04e0cc9c9c4c94540
  bbox:
  - -116.556763
  - 43.576318
  - -116.556499
  - 43.576508
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000329 — Nampa and Meridian Irrigation District Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

single-story flat-roof rectangular brick on concrete basement, 60x36ft, long front seven bays inset centered entrance, sides four bays, tall narrow windows flat-arched stone heads key/side stones, outset stone sills, triple boxed cross-vents above string course below modillioned iron cornice, parapet smooth coping, recessed entry concrete steps, tall sash nine-light upper, square basement windows beneath. Photo view from northwest.

## Match decision

nearest dist2.6m score37.4 area210m2, 18.7x11.3m vs documented 18.3x11.0m exact.
Anchor = footprint ring vertex-mean (-116.556631000, 43.576413000), never the NRHP point
(-116.55647453299997, 43.57640534700005). Overture 2026-12-16.0, GERS 89ceacea-155f-4bbb-ac36-e4551a7691ee v2,
score 37.4, dist 2.6m, area 210.0m2.
footprintProblem: none. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 136deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 4.8 m / total 5.1 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.56, 0.32, 0.24, 1], roof [0.34, 0.32, 0.3, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: blocked windows shown glazed as originally; rear bays conservative. Mapillary not used — nomination text/photos were sufficient.

## Judge reviews

Scores: 4.0/4.0/3.5/4.0/4.5 = 4.00
Verdict: PASS
Largest discrepancy: Rear elevation is blank and the modillioned cornice and boxed cross-vents are only minimally modelled
footprintProblem: none
