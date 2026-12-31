---
nrhp_ref: '87001110'
name: 1908 Clovis City Hall and Fire Station
state: new-mexico
county: curry
city: Clovis
address: 308 Pile St.
gers_id: 4562d73a-f29e-4ce6-b31f-f87f62099eeb
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.20102717500001
lat: 34.401008974999996
eave_height_m: 7.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001110.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001110.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001110
sculpt: sculpt.py
anchor:
  lon: -103.20102717500001
  lat: 34.401008974999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b3220fe9dccc59c0f1c869995633414053e68b62decc59c0ce4eab8d56334140234be658decc59c04dde5bec513341404ee7d4dfdccc59c00618f1f851334140b3220fe9dccc59c0f1c8699956334140
  bbox:
  - -103.2010733
  - 34.4009376
  - -103.2009811
  - 34.4010803
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001110 — 1908 Clovis City Hall and Fire Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

1908 two-story rectangular flat-roof Brick Commercial city hall/fire station, east main facade, red brick with blonde-brick parapet cap and segmental-arch openings, four second-floor bays divided by five pilasters, corbelling, asymmetrical ground-floor doors/windows and former vehicle doors.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 0: GERS `4562d73a-f29e-4ce6-b31f-f87f62099eeb` v1, score 90.0, dist 0.0 m, area 129.8 m², sources Esri Community Maps.

Point-in-footprint, score 90; narrow rectangle fits mid-block building.

Anchor = primary footprint ring vertex-mean (-103.20102717500001, 34.401008974999996), never the NRHP point
(-103.20099063699996, 34.40106167400006).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 0° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 7.6 m / total 8.2 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Red brick, blonde parapet cap, five pilasters/corbelling and segmental-arch four-bay facade absent; openings irregular/boarded.

Stage-5 changes: red brick with blonde parapet cap and five blonde pilasters dividing four segmental-arch bays; corbelled courses; former vehicle doors with arch heads and slats; date panel; regular side/rear arched windows; flat segmented cap. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Four-bay segmental-arch facade regularised: each bay given a large arched window with blonde surround and muntin grid between projected pilasters, ground vehicle doors and entry enlarged with arch heads, side walls fenestrated with regular arched windows and corbelled courses so they are not blank red slabs. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: shared-wall side simplified. Boarded/altered openings follow nomination rhythm.

## Judge reviews

None yet — awaiting independent judge.
