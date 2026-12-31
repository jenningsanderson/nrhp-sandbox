---
nrhp_ref: 02001497
name: Zion Baptist Church
state: mississippi
county: kemper
city: Collinsville
address: Little Zion Church Rd. W, 2 mi. N of Lauderdale/Kemper County Line
gers_id: 1f8f0e2c-9c3e-48ba-ac25-821cb47aa919
overture_version: 2
status: finished
held_reason: null
lon: -88.88167
lat: 32.6090738
eave_height_m: 4.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001497.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001497.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001497
sculpt: sculpt.py
anchor:
  lon: -88.88167
  lat: 32.6090738
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a557b9066c3856c04098254bf74d4040e00d0e9b6d3856c0b680d07af84d40403337df886e3856c0e281b7f6f44d4040f8808af46c3856c06b990cc7f34d4040a557b9066c3856c04098254bf74d4040
  bbox:
  - -88.8817465
  - 32.609002
  - -88.8815934
  - 32.6091455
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
  sculptor_agent: 7a4b8150-76c0-4a81-8c06-bb88db3dea5c
  judge_agent: ff47b913-dfd0-401a-9e29-7d835ff8ea19
  fix_agent: 43c69328-c418-4e7c-bb6e-fa00b6541751
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02001497 — Zion Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed: Photos PDF or Text-embedded photos viewed)

Front-gabled weatherboard church, steeply pitched galvanized-tin roof, triangular-peaked louvered gable vent, tall triangular-peaked five-pane windows (four per side, paired at rear), simple SW facade entry. Photos 1-2 viewed.

## Match decision

Chosen GERS `1f8f0e2c-9c3e-48ba-ac25-821cb47aa919` v2. score 78.8, dist 4.5 m, area 129 m2, Overture name 'Zion Church' name-sim 0.73.
Anchor = footprint ring vertex-mean (-88.8816700, 32.6090738), never the NRHP point
(-88.88154812599998, 32.60909489100004).

## Model / stages / palette / heights

1. Massing: footprint-rooted documented block(s) [(0, 0, 9.9, 13, 4.2, 'gable_v')] (ou,ov,W,D,eave,roof),
   front at +v (225 deg from east).
2. Openings/features: 3 front bays, 4 side bays, 1 floor(s),
   gothic openings per Section 7/photos.
3. Refinement: porch=none, chimneys=[], extras=['vent', 'steps', 'cross'];
   bands/sign/lettering simplified as noted.

Heights eave 4.2 m / total 7.6 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary checked only where
match was ambiguous (no coverage found); not used for form.

## Judge reviews

None yet — awaiting independent judge.
