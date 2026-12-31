---
nrhp_ref: '82003341'
name: Taos Inn
state: new-mexico
county: taos
city: Taos
address: Pueblo del Norte
gers_id: 87cfc51b-889e-4a11-af2d-142496a0c941
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.57290607
lat: 36.40751278
eave_height_m: 3.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003341.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003341.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003341
sculpt: sculpt.py
anchor:
  lon: -105.57290607
  lat: 36.40751278
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a00000023b42feaa4645ac0c9b6c2aa30344240e5ba849ea8645ac0e561a1d634344240ee505e75ae645ac0b784d78926344240c5477a07ae645ac02e45a8082634424071b9b024af645ac0a19630e422344240b427dc86ac645ac0dd44888620344240972b723eab645ac01723b7cb233442402882380fa7645ac02a55a2ec2d34424010711871a6645ac0847291312d34424023b42feaa4645ac0c9b6c2aa30344240
  bbox:
  - -105.5731899
  - 36.4072426
  - -105.5725656
  - 36.4078625
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8d9336c-c46a-4b8b-ba4c-eb2857c5f2fd
  judge_agent: a20b998c-6845-4f84-9089-d4cd2f2710fb
  fix_agent: 645ee873-8826-447a-8a6e-b7408728e9c0
  rejudge_agent: 3bef84d5-fae2-4d57-b961-cc1fa3110749
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003341 — Taos Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Taos Inn: seven adobe structures combined, three forming west/Pueblo del Norte front facade, all stuccoed, mostly one story flat roof; Tarleton House U-plan with second story + pyramid roof/cupola over patio, Martin House north third with undulating parapet, ornate window molding, extending vigas, Puebloid corner doorway, oriel window above; south one-story section with porch door. Photos viewed: front facade looking north, right side of facade.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed (cache-nm8).

## Match decision

Chosen GERS `87cfc51b-889e-4a11-af2d-142496a0c941` v3, score 90.0, dist 0.0 m,
area 1449.1 m², name None, evidence ['point-in-footprint', 'dist 0.0m'].
Top candidate score90.0 point-in-footprint area1449.1m2 - merged inn complex incl. rear structures; identity by point/address, individual historic houses not separable.
Anchor = footprint ring vertex-mean (-105.57290607, 36.40751278), never the NRHP point
(-105.57270221999994, 36.40772353500006).
Footprint problem: merged seven-structure complex footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 71.71×28.52 m plan on footprint axes
   (u at 49.3°, front at +v), flat roof, eave 3.6 m / total 7.2 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: documented features in sculpt.py stage-3 block (portal/towers/buttresses/chimneys as applicable).

Heights: eave 3.6 m / total 7.2 m from nomination form and
photo proportion. Gaps/inference flagged above; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — held awaiting independent judge.

## Stage 5 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Three stepped facade structures; Tarleton second story with pyramid roof + cupola, oriel volume, molding band; undulating parapet blocks; facade openings/door on front footprint edge. Remaining: seven-structure split simplified to three; U-plan patio not carved.

## Stage 6 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Merged shell demoted to a low outline wall and the complex separated into seven stepped volumes; Tarleton U patio carved with a light floor between front/west/east arms under the pyramid roof and cupola, undulating Martin parapet, oriel and molding band on the front faces, facade door/windows enlarged and proud on each structure's actual front wall; stucco with explicit baseColorFactor. The seven-structure split inside the merged footprint is inferred placement, not documented fact. Remaining: merged footprint.
