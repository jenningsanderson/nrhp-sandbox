---
nrhp_ref: 13000008
name: Union Meetinghouse--Universalist Church
state: new-hampshire
county: rockingham
city: Kensington
address: 97 Amesbury Rd.
gers_id: 63ed3663-4ae9-4e62-8d3c-9202c0f6b87f
overture_version: 1
status: finished
held_reason: null
lon: -70.9453349
lat: 42.9313381
eave_height_m: 6.0
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000008.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000008.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000008
sculpt: sculpt.py
anchor:
  lon: -70.9453349
  lat: 42.9313381
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004c91d7de82bc51c0c0e1aa5736774540e3bbde477fbc51c09fe925c632774540ef1010dd7dbc51c00e23ced43577454059e6087481bc51c0301b5366397745404c91d7de82bc51c0c0e1aa5736774540
  bbox:
  - -70.9454877
  - 42.931237
  - -70.9451821
  - 42.9314392
publishable: true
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

# 13000008 — Union Meetinghouse--Universalist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Text+photos in Text PDF: 1839-40 Greek Revival 1.5-story clapboard gable-front, granite underpinnings, paneled corner pilasters/frieze/cornice, tall 20/20 sash shutters keystoned blind fanlights, 2 bays wide 3 deep, twin facade entries sidelights/entablature granite steps, 12/8 above doors, blind fan in pediment, panels between, ca.1860 2-stage belfry louvered openings Gothic pinnacles, rear pair 20/20 + attic 6/6, rear brick flue chimney.

Mapillary: see evidence above; imagery CC BY-SA 4.0 with creator named where used, otherwise not used / none found.

## Match decision

Confident reassigned: 63ed3663 exact name 'Union Meetinghouse-Universalist Church', area266, centroid 5m from nomination lat/lon 42.931302,-70.945312; tranche dist213.8m only because NPS locator point offset north. Town hall NE / Congregational E candidates rejected by name/layout in text.
Chosen GERS `63ed3663-4ae9-4e62-8d3c-9202c0f6b87f` v1, identity: confident reassigned exact-name + nomination coordinates.
Anchor = footprint ring vertex-mean (-70.945334900, 42.931338100), never the NRHP point [-70.94481934799995, 42.933326426000065].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on u axis -33.8° from east, roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/steps, dormers/pinnacles as documented; lettering not modelled.

Heights eave 6.0 m / total 13.4 m from nomination/web form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 13000008 Union Meetinghouse--Universalist Church
Judge agent: separate judge (76c8ce00-9615-4cd3-a97c-5c9b19937a32)
Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Side tall sash modelled as arches and corner pilasters omitted; use rectangular 20/20 sash with keystoned fanlights, add pilasters.
footprintProblem: none
1.5-story gable-front clapboard church, twin facade entries, blind pediment fan and 2-stage belfry with pinnacles match.
Three tall side bays and rear pair/attic window regular; belfry louvered arches present.
White clapboard/dark roof/granite base correct; rear exterior chimney present.
Exact-name footprint at nomination coordinates (266 m2); 20x12m plan fits well.
