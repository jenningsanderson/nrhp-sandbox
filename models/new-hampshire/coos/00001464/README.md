---
nrhp_ref: 820
name: Weeks, William Dennis, Memorial Library
state: new-hampshire
county: coos
city: Lancaster
address: 128 Main St.
gers_id: e108e5b6-1918-4ee4-bd8f-2dba44fc26f0
overture_version: 2
status: finished
lon: -71.5707315
lat: 44.4910295
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001464.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001464.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001464
sculpt: sculpt.py
anchor:
  lon: -71.5707315
  lat: 44.4910295
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001c000000502e32a685e451c0af46d15ed83e4640e030d12085e451c008a63fa0d83e464033d307dc84e451c0f1f3df83d73e4640935742d282e451c0d9f39084d83e4640fe0a992b83e451c0a83baaf5d93e46403a26e6b482e451c0c6de8b2fda3e46407050b12083e451c0e98024ecdb3e464069d5f89683e451c0cbdd42b2db3e4640fe07fdf183e451c06ba1bf2bdd3e464068e32dfc85e451c083a10e2bdc3e464080e0e0c185e451c0a8d94d3adb3e4640f1dd414786e451c04e7adff8da3e4640fdd0162186e451c001c92a5bda3e464074ea6fae86e451c0cb25fa21db3e4640a3e1390087e451c0197b8a77db3e46405ba5057987e451c00d71ac8bdb3e4640d87e32c687e451c024511eccdc3e4640e9c946318ae451c019a99c9bdb3e464042b687188ae451c001dd9733db3e46405a68e7348be451c0e9e280a7da3e46403cdc0e0d8be451c0f6341603da3e4640b26895f48be451c0e46d0091d93e4640d7e5ef398be451c0da6f928bd63e46405a8528ba89e451c0aad15048d73e4640605c058c89e451c0b0f0e489d63e464074d3669c86e451c014f8d4fbd73e4640034ccfaa85e451c00e7d1c72d83e4640502e32a685e451c0af46d15ed83e4640
  bbox:
  - -71.5710422
  - 44.4909222
  - -71.5704777
  - 44.4911246
publishable: true
held_reason: null
footprint_problem: merged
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
  sculptor_agent: 96a67e14-539c-4893-a3c9-17b0fa3efe3a
  judge_agent: 666637e7-2c6d-45e4-990a-145782ca0a8a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001464 — Weeks, William Dennis, Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

1906 Beaux Arts, single story on raised basement, rectangular 60x40ft original with projecting central entry pavilion, 3 bays x 2 deep, buff brick stone trim, hip asphalt roof, interior brick chimneys at rear side slopes, stone quoins, pedimented pavilion parapet with acroteria, large mullioned windows flanking entry, bow window each side elevation, 1998 rear/west addition brick hip-with-deck slightly lower, connector and 40ft-square component. Photos 1-2 viewed (front, side/addition).

## Match decision

confident: score 37.4 margin over 17.1, dist 2.6m, 617.2m2 merged original+addition footprint consistent with nomination dimensions. Chosen GERS `e108e5b6-1918-4ee4-bd8f-2dba44fc26f0` v2, score 37.4,
dist 2.6 m, area 617.2 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.5707315, 44.4910295), never the NRHP point
(-71.57060575199995, 44.49092864900007).

## Model / stages / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 5°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys/domes/turrets, porch/steps as documented.

5. Fix round stage-5 (judge 3.40, side bow windows absent / pyramid pediment): east side rebuilt as two-deep bays with a full octagonal bow window (base, cornice cap, three sashes); west bow modelled at the exposed north end of the west wall, the rest absorbed by the 1998 connector (noted, not hidden). Pyramid replaced by a true triangular pediment with tympanum, raking caps and acroteria at corners and apex. Alternating stone quoins added at all four original corners. Addition roofs given flat decks (hip-with-deck) and fewer, larger mullioned windows instead of invented regular rhythm. Regression check: front three-bay rhythm and regular sash sizes retained.

Heights eave 6.2 m / total 8.8 m from nomination form and photo
proportion. Unseen elevations follow documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 00001464 Weeks, William Dennis, Memorial Library
Judge agent: separate judge 666637e7-2c6d-45e4-990a-145782ca0a8a
Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Side bow windows absent and pavilion pediment is a pyramid; add bow windows, quoins/acroteria and a true pediment.
footprintProblem: merged

Original 60x40ft hip-roof block, projecting pavilion, buff brick and rear chimneys read correctly against Section 7/photos.
Front three-bay rhythm is right, but side elevations get three flat windows instead of the documented two-deep bays with a bow window each side.
1998 addition is modelled as two generic hip blocks filling the merged 617m2 footprint, with invented regular windows.
Stone quoins and acroteria are missing; columns/steps/bands only partly carry the Beaux Arts identity.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: 1998 addition still two generic hip-with-deck blocks and west bow is absorbed by connector; articulate addition / verify west bow against photos.
footprintProblem: merged
Stage-5 render shows east octagonal bow, two-deep side bays, true triangular pediment with acroteria and corner quoins; front three-bay rhythm retained, no window-regularity regression.
Addition windows are fewer/larger and roofs now hip-with-deck, but addition remains generic inside the merged original+addition footprint.
Improvement vs prior mean 3.40 (+0.40); pass bar met with footprint fit 3.
