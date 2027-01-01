---
nrhp_ref: 96001027
name: Art Building
state: colorado
county: otero
city: Rocky Ford
address: Arkansas Valley Fairgrounds, near jct. of Main St. and US 50
gers_id: 76868435-0fe7-46f5-8c40-fb2df15e2f4b
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.7021577625
lat: 38.05542375
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001027.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001027.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001027
sculpt: sculpt.py
anchor:
  lon: -103.7021577625
  lat: 38.05542375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000085155dcdf0ec59c0b8a173c817074340d813b8d0f0ec59c030d80ddb16074340df35e84befec59c04e1fcbcc160743402c184b47efec59c071091bf917074340f7a864a5eeec59c05fcc3bf317074340bbecd79deeec59c0ff19efd819074340784dfeddf1ec59c082caf8f71907434049c961e6f1ec59c0475c5bd31707434085155dcdf0ec59c0b8a173c817074340
  bbox:
  - -103.7022644
  - 38.0553833
  - -103.702064
  - 38.05548
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.2
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 1.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96001027 — Art Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; octagonal plan approximated on footprint, concave hip. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Now commonly referred to as the Arts and Flower Building, the structure is 300 feet in circumference and contains approximately 2,152 square feet. The building sits on a single row of cement blocks that rest on a concrete footer. The low pitched, concave, hipped roof was originally covered with wood shingles. At an unknown date, brick planters were installed on either side of the entry doors. Newspapers were stored in basement of Gazette Building, and most have since been destroyed when basement flooded.

## Match decision

Chosen GERS `76868435-0fe7-46f5-8c40-fb2df15e2f4b` v4, score 18.5, dist 21.5 m,
area 149 m², sources Microsoft ML Buildings. score 18.5 dist 21.5m area 149m2 margin 0.2.
Anchor = footprint ring vertex-mean (-103.7021577625, 38.05542375), never the NRHP point [-103.70250720499996, 38.05548718800003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.8×9.4 m block on footprint axes
   (u at 178.7°, front at +v), hip roof per nomination/photo.
2. Openings/features: 4 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands; octagonal plan approximated on footprint, concave hip.

Heights eave 3.6 m / total 6.4 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood siding walls [0.88, 0.86, 0.8, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 96001027 Art Building

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2/2/1.5/3.5/2 = 2.20 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: octagonal plan with concave hipped roof rendered as rectangular hip block; footprint shape contradicts nomination
footprintProblem: wrong-shape
