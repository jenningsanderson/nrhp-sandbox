---
nrhp_ref: 13000006
name: North Hampton Town Hall
state: new-hampshire
county: rockingham
city: North Hampton
address: 231 Atlantic Ave.
gers_id: 07391a9b-75c8-48b5-ba04-e1def2ba76f8
overture_version: 2
status: finished
held_reason: null
lon: -70.82945395
lat: 42.97331895
eave_height_m: 5.8
total_height_m: 14.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000006.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000006.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000006
sculpt: sculpt.py
anchor:
  lon: -70.82945395
  lat: 42.97331895
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005b77989b14b551c0d6897038987c454066d7625c16b551c02f17f19d987c4540121e238f16b551c00c4746bd967c4540bf4ddaaf16b551c04803d3c4967c454042881a3b17b551c06ed7f099917c4540c686133d15b551c0c8500427917c45400dac3eb214b551c024ffdd4c967c4540d21dc4ce14b551c0363cbd52967c45405b77989b14b551c0d6897038987c4540
  bbox:
  - -70.8295429
  - 42.9731797
  - -70.8293828
  - 42.9734075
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

# 13000006 — North Hampton Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Text+photos in Text PDF viewed: 1844 Greek Revival clapboard, granite foundation, recessed-panel pilasters/entablature, front pediment semi-elliptical blind fan, asphalt gable, 2-stage square tower +1920 clock stage pyramidal roof gold weathervane, open belfry arched openings Revere bell, center south entrance platform, 6/6 front windows, side 4 evenly spaced 12/12 (1886 rear addition), basement east doors.

Mapillary: see evidence above; imagery CC BY-SA 4.0 with creator named where used, otherwise not used / none found.

## Match decision

REJECTED top b96b7f8e score105.6 point-in-footprint area1482 name 'North Hampton Fire & Rescue' - wrong identity/oversize merged. Reassigned 07391a9b exact name 'North Hampton Town Hall' dist38.3m area230, 10x24m gable-front form fits text/photo; NPS point sits in fire station footprint south.
Chosen GERS `07391a9b-75c8-48b5-ba04-e1def2ba76f8` v2, identity: confident reassigned exact-name.
Anchor = footprint ring vertex-mean (-70.829453950, 42.973318950), never the NRHP point [-70.82994447799996, 42.97351117200003].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on u axis -9° from east, roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/steps, dormers/pinnacles as documented; lettering not modelled.

Heights eave 5.8 m / total 14.8 m from nomination/web form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 13000006 North Hampton Town Hall
Judge agent: separate judge (76c8ce00-9615-4cd3-a97c-5c9b19937a32)
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Clock stage modelled with dark disc windows and belfry as solid walls; make open arched belfry and proper clock faces.
footprintProblem: none
Greek Revival gable-front block plus lower rear addition and 2-stage front tower with pyramidal cap match text/photos.
Side four tall windows, centre door, pediment blind fan present; front pilasters/entablature only suggested by bands.
White clapboard, dark asphalt roof, granite-toned base plausible; weathervane token.
Exact-name reassignment correctly rejects fire-station footprint; 10x16m+addition fills 230 m2 footprint.
