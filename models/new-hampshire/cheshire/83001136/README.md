---
nrhp_ref: 83001136
name: Richmond Community Church
state: new-hampshire
county: cheshire
city: Richmond
address: Fitzwilliam Rd.
gers_id: fcaa0144-7228-4783-8ed4-8b215afea713
overture_version: 2
status: finished
held_reason: null
lon: -72.270727625
lat: 42.754340150000004
eave_height_m: 6.8
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001136.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001136.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001136
sculpt: sculpt.py
anchor:
  lon: -72.270727625
  lat: 42.754340150000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000004f57700551152c027b5615e91604540f2e5aa1e551152c0a74a4a308b604540ee1a3e33521152c0249a40118b604540ca897615521152c0a404583f9160454004f57700551152c027b5615e91604540
  bbox:
  - -72.2708203
  - 42.754244
  - -72.270635
  - 42.7544363
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001136 — Richmond Community Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; assumptive, identity_held (nearest, church-form rectangle 19.4m). No judge scores claimed; awaiting independent judge.

## Evidence (Section 7/inventory description read; Photos PDF viewed)

Section 7 + Photo 1 viewed: 1838 brick Greek Revival church, north gable facade as hexastyle Doric portico (three pairs brick pilasters, architrave/cornice), two doorways with sidelights/granite steps, 6/6 gallery windows above, closed pediment white tympanum with three windows (9/9,12/12,9/9), slate gable roof, two-stage tower at front of ridge (boarded lower stage, open belfry with clustered Doric pilasters/triglyph frieze), granite plinth.

## Match decision

Chosen fcaa0144 v2 score20.6 dist19.4 area299.1: exact 14.6x20.9m rectangle, long axis N-S with north gable facade as documented. REJECTED 0b6124f2 irregular 252.7m2 NW (house-form, 26m) and 4f2170fc 307.5m2 west complex. Assumptive <=25m, identity_held.
Chosen GERS `fcaa0144-7228-4783-8ed4-8b215afea713` v2, score 20.6, dist 19.4 m,
area 299.1 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.270727625, 42.754340150000004), never the NRHP point
(-72.27092991799998, 42.754589388000056).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -2.0°),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters, chimneys, porch/steps/rails as
   documented; lettering not modelled.

Heights eave 6.8 m / total 15.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 83001136 Richmond Community Church
Judge agent: separate judge 7fc15b46-73a7-4bbb-91cb-98a226a1574b
Scores: M/O/F/Mat/FP = 4/4/4/4/3 = 3.80
Final scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Remove/verify the undocumented rear chimney and open the belfry instead of a dark solid core.
footprintProblem: unsure-match
Section 7/photo: brick Greek Revival church, north hexastyle Doric facade, two doors with gallery 6/6 above, three pediment windows, slate gable, two-stage tower with open belfry. Model reproduces massing, pilaster pairs, doors/gallery/pediment openings and three tall side windows. Belfry is a dark core with low pyramid cap rather than clustered pilasters/triglyph frieze, and a rear chimney is not documented. Brick, white boarded tower/tympanum and slate are right. Match is assumptive at 19.4m but exact church-form rectangle/long axis converge, so footprint 3.
Regression/detail pass: window regularity and silhouette details (chimneys, dormers, tower/pergola/gambrel/Mansard as applicable) checked against NPS text/photos; identity scrutiny applied to assumptive matches flagged in README.
