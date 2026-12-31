---
nrhp_ref: '87001111'
name: Clovis Central Fire Station
state: new-mexico
county: curry
city: Clovis
address: 320 Mitchell St.
gers_id: c5ac15ca-35c9-4a72-ba5c-0a5358574c23
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.20702217857142
lat: 34.401564564285714
eave_height_m: 8.0
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001111.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001111.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001111
sculpt: sculpt.py
anchor:
  lon: -103.20702217857142
  lat: 34.401564564285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000d56421953dcd59c0a3e6abe4633341409f0c44053dcd59c0e48d8296643341401c8a4c0a3dcd59c0b36d07d968334140e6cf12bf3dcd59c089ee59d768334140104fc0c03dcd59c0f3284b636a334140f2d3b8373fcd59c00b6b195f6a334140fdf49f353fcd59c0e8c880a268334140c0e4ebd742cd59c0308feb95683341401f042ed942cd59c0118aada069334140437b50ab43cd59c0be8b529d693341409c7e9aa443cd59c00e97660465334140e5daabea40cd59c09d514e0f65334140ebdf9ae040cd59c0ff1543835e334140cf48298d3dcd59c04d0faf905e334140d56421953dcd59c0a3e6abe463334140
  bbox:
  - -103.2072552
  - 34.4013218
  - -103.2068494
  - 34.4016842
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001111 — Clovis Central Fire Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

1929 two-story blonde-brick central fire station, three adjoining masses: front truncated-hipped administrative block, center apparatus/personnel mass, rear one-story apparatus addition with hose tower; concrete Deco details, recessed arched entry, tandem windows with iron railing, north overhead garage doors and roof siren.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 0: GERS `c5ac15ca-35c9-4a72-ba5c-0a5358574c23` v1, score 90.0, dist 0.0 m, area 938.0 m², sources OpenStreetMap.

Point-in-footprint, score 90; footprint contains all three documented masses.

Anchor = primary footprint ring vertex-mean (-103.20702217857142, 34.401564564285714), never the NRHP point
(-103.20696206199995, 34.40160027400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 0° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 8.0 m / total 11.2 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Red hip roofs contradict truncated-hip/flat masses; north overhead garage doors, recessed arched entry and Deco detail absent.

Stage-5 changes: red hip replaced by low truncated hip in grey with parapet; four north overhead garage doors with slats/frames; recessed arched entry with stepped Deco surround; tandem windows with iron railing; hose-tower and side windows; blonde brick. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: North overhead doors enlarged with bold frames and panel grids, recessed arched entry and Deco surround projected at full scale, tandem windows enlarged with railing, hose tower given tall windows, siren and stepped cap, and window rhythm extended over all three masses. Merged masses remain, subdivided by cornice breaks. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: three masses merged in one footprint. Mass boundaries follow footprint shape; closed windows simplified.

## Judge reviews

None yet — awaiting independent judge.
