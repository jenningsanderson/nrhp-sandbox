---
nrhp_ref: 80000290
name: All Saints' Church
state: new-hampshire
county: hillsborough
city: Peterborough
address: 51 Concord St.
gers_id: 1383c53b-f017-4f25-8388-03c0c9d35e75
overture_version: 2
status: finished
held_reason: null
lon: -71.94575079583333
lat: 42.880514812499996
eave_height_m: 6.0
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000290.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000290.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000290
sculpt: sculpt.py
anchor:
  lon: -71.94575079583333
  lat: 42.880514812499996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000007900304388fc51c0259012bbb6704540727f3f468afc51c001fcae63b7704540cbc7a4758afc51c0bb97a02bb6704540b3b3e89d8afc51c0561ae725b5704540cc71b8a088fc51c00f6e217eb47045400d784fd488fc51c0ec55bf2db3704540a323b9fc87fc51c0167948e7b2704540ea17361488fc51c0b185c54db27045400803cfbd87fc51c0ec134031b27045400274a95b87fc51c0d5a35f11b2704540fc40a84187fc51c0b00ffcb9b27045408b5a50ce86fc51c087623c94b270454009933d9d86fc51c0330285d5b37045405633219c85fc51c07a6ccb80b37045402d584f5285fc51c0b6285888b3704540c2d20a1d85fc51c0390774cbb3704540aa622afd84fc51c051a5660fb470454086ff740385fc51c00f6e217eb470454057a9ea2f85fc51c0a9bc1de1b4704540dfff22c385fc51c0cd64ee10b5704540865b994b85fc51c0131fe91db8704540f7274c7386fc51c084ee377fb870454074d3669c86fc51c04ff51a71b7704540ea17361488fc51c0c6f76aecb77045407900304388fc51c0259012bbb6704540
  bbox:
  - -71.9459605
  - 42.8804342
  - -71.945617
  - 42.8806304
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 80000290 — All Saints' Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Peterborough granite rough ashlar Norman/Early English cruciform church, altar east, equal transepts, apsidal chancel + small apsidal lady chapel east of south transept, square central tower over crossing two recessed lancets per side plain parapet, tall lancets, wagon-wheel rose over west entrance, corner buttresses west. Photos frontal (rose/arched door/transept roofs) + side (tower, nave lancets). Rectory south / vestry north are separate candidates, rejected.

## Match decision

assumptive reassigned: REJECT top 84610f06 (north, vestry with east ell) and 7b26e441 (southwest rectory); chosen 1383c53b score25.8 dist14.2 area329 east/set-back cruciform-diagonal footprint between rectory/vestry, photo2 facing SE; identity_held=true. Chosen GERS `1383c53b-f017-4f25-8388-03c0c9d35e75` v2, score 25.8,
dist 14.2 m, area 328.6 m². Anchor = footprint ring vertex-mean
(-71.94575079583333, 42.880514812499996), never the NRHP point [-71.94609995199994, 42.88065054700007].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at -11.7°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/columns/balustrade, tower/
   dormer/steps as documented; lettering not modelled.

Heights eave 6.0 m / total 15.0 m from nomination form and
photo proportion. Unseen elevations follow documented rhythm; gaps flagged in
match decision. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80000290 All Saints' Church
Judge agent: ed95268d-a095-4f70-9066-055bf6d286cd
Final scores: 4/4/3/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Confirm the reassigned cruciform footprint independently, then add the apsidal lady chapel, tower parapet/corbel table and west cross finial.
footprintProblem: unsure-match

Cruciform granite church with equal-ish transepts, central square tower, paired tower lancets, tall nave lancets, rose disc over arched west door and apsidal chancel matches frontal/side photos.
Lady chapel east of the south transept and sacristy/organ massing are missing; tower top is an open flat band without plain parapet, and rose is a plain disc, not wagon-wheel tracery.
Match was reassigned away from rectory/vestry at 14.2 m with identity_held; cruciform form convergence supports it, but footprint fit stays 3 until verified.
