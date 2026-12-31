---
nrhp_ref: '78001819'
name: Richardson Store
state: new-mexico
county: quay
city: Montoya
address: Off I-40
gers_id: a830be86-850f-45f9-823b-726913236492
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.065250025
lat: 35.0953804375
eave_height_m: 4.2
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001819.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001819.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001819
sculpt: sculpt.py
anchor:
  lon: -104.065250025
  lat: 35.0953804375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003c4aca822e045ac043c0c69a368c4140ee7e70992e045ac0d87f9d9b368c41405fdb91a02e045ac00a8cab80318c4140555689682a045ac0ff53bb70318c4140d8d880632a045ac0f7cc9200358c414037efeeb72c045ac05c08cd09358c4140ba71e6b22c045ac02a02f797388c4140b3abda7f2e045ac0d1feac9e388c41403c4aca822e045ac043c0c69a368c4140
  bbox:
  - -104.0653459
  - 35.0952588
  - -104.0650872
  - 35.0954779
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001819 — Richardson Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

1928 native red-sandstone general store/residence, L plan, 30 ft facade with two plate-glass windows each side of recessed entrance, heavy portico over gasoline pumps, painted advertisements and Richardson's General Store lettering, 75x30 ft store room, residence across south leg, small pump-house addition at northeast corner.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 0: GERS `a830be86-850f-45f9-823b-726913236492` v4, score 35.5, dist 4.5 m, area 410.3 m², sources Microsoft ML Buildings.

Score 35.5, 4.5 m; L-shaped footprint and dimensions match store/residence plan.

Anchor = primary footprint ring vertex-mean (-104.065250025, 35.0953804375), never the NRHP point
(-104.06513838699999, 35.095412716000055).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 0° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 4.2 m / total 5.7 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Heavy portico over pumps, plate-glass storefront and painted lettering absent; oversized hip roofs contradict low store/residence photo.

Stage-5 changes: oversized hip roofs replaced by low flat roofs with parapets; heavy pump portico slab/beam on square posts; four plate-glass storefront windows with mullions; painted lettering band with letter bars; residence door/windows; red sandstone. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Plate-glass storefront rebuilt as large panes with bold mullions and transom under the pump portico, painted lettering enlarged on a projecting band with thick pale bars (also on the side wall), gas pumps enlarged with globes, residence windows/door regularised. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: later additions simplified. Painted lettering simplified to sign bands.

## Judge reviews

None yet — awaiting independent judge.
