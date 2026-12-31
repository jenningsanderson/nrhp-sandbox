---
nrhp_ref: 100005705
name: Rye Town Hall
state: new-hampshire
county: rockingham
city: Rye
address: 10 Central Rd.
gers_id: e446ab02-d65e-4067-990a-c5cbdd6a423f
overture_version: 2
status: finished
held_reason: null
lon: -70.77334142
lat: 43.0105004
eave_height_m: 6.8
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005705.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005705.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005705
sculpt: sculpt.py
anchor:
  lon: -70.77334142
  lat: 43.0105004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000e47f97be7cb151c0d860866b5a8145401137a79281b151c0cd5ce0f258814540f437a11081b151c016a5846055814540fc20263c7cb151c021a92ad9568145409d5d08837cb151c0e4709cca58814540e47f97be7cb151c0d860866b5a814540
  bbox:
  - -70.7735335
  - 43.010418
  - -70.7732077
  - 43.0105719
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100005705 — Rye Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Not-digitized at NPS; Mapillary pano 140301734814212 by amidave CC BY-SA viewed + web: 1839 Greek Revival Methodist church, town hall 1873, main 38x58ft, additions 1890 15x35ft +1911 8.5x35ft rear, raised ground story, bell tower moved forward to gable front, monumental windows, white clapboard dark shutters, 2-story side elevation 5 tall upper windows.

Mapillary: see evidence above; imagery CC BY-SA 4.0 with creator named where used, otherwise not used / none found.

## Match decision

Confident: e446ab02 score59.0 dist6.0m area298 name 'Rye Town Hall' exact, margin clear.
Chosen GERS `e446ab02-d65e-4067-990a-c5cbdd6a423f` v2, identity: confident.
Anchor = footprint ring vertex-mean (-70.773341420, 43.010500400), never the NRHP point [-70.77359683499998, 43.010481137000056].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on u axis 12.2° from east, roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/steps, dormers/pinnacles as documented; lettering not modelled.

Heights eave 6.8 m / total 13.8 m from nomination/web form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 100005705 Rye Town Hall
Judge agent: 30ed97ee-0195-41e3-abd5-bd66e1e0d86e (separate judge)
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Bell tower is a full-height projecting tower; in the Mapillary photo it rises from the gable front above the eave, and dark shutters are missing.
footprintProblem: none
Main block 17.5x11.6 m matches the documented 38x58 ft, with raised ground story and rear addition inside the named footprint.
Side elevation carries 5 tall upper windows over 5 lower windows, matching the photo rhythm.
White clapboard, dark roof, arched belfry openings and pyramidal cap give the correct Greek Revival church/town-hall silhouette.
Tower placement and missing shutters are fixable detail errors, not identity problems.
