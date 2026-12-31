---
nrhp_ref: '100003219'
name: Willard Mercantile Company
state: new-mexico
county: torrance
city: Mountainair
address: 101 E Broadway
gers_id: a17845cc-0501-4808-87fe-37c302bef093
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.24026725
lat: 34.5206748875
eave_height_m: 4.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003219.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003219.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003219
sculpt: sculpt.py
anchor:
  lon: -106.24026725
  lat: 34.5206748875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e052848a608f5ac0f2c7fec3a7424140b5de6fb4638f5ac098c4b4caa7424140325c78b9638f5ac0e318c91ea1424140ec736b88608f5ac03c1c1318a1424140a0dff76f5e8f5ac0545ee113a1424140b821c66b5e8f5ac0fed71423a6424140f9e241695e8f5ac07a77bf65a942414081334289608f5ac06235f169a9424140e052848a608f5ac0f2c7fec3a7424140
  bbox:
  - -106.2404617
  - 34.5205407
  - -106.2401374
  - 34.5207951
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100003219 — Willard Mercantile Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

c.1916 one-story structural-clay-tile mercantile, stucco, centered entrance, three large display windows with transoms, wood storefront, pressed-metal cornice, rear two-story pyramidal-roof elevator tower; later building to east is not the historic mercantile.

Nomination availability: Photos PDF not digitized; photos embedded in Text PDF and viewed there. Mapillary not used for this model.

## Match decision

candidate 0: GERS `a17845cc-0501-4808-87fe-37c302bef093` v2, score 90.0, dist 0.0 m, area 737.7 m², sources OpenStreetMap, Microsoft ML Buildings.

Point-in-footprint, score 90. Footprint merges rear ranges; historic main block and elevator tower modelled, later east building excluded.

Anchor = primary footprint ring vertex-mean (-106.24026725, 34.5206748875), never the NRHP point
(-106.24034299999994, 34.520560000000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 0° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 4.6 m / total 7.4 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Hip/sloped roofs replace flat parapet mercantile; rear elevator tower is undersized/misplaced versus rear photo.

Stage-5 changes: flat parapet with segmented flat cap replacing sloped read; rear two-storey pyramidal elevator tower enlarged/raised with windows; three display windows + transoms, wood storefront posts, pressed-metal cornice letter bars. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Rear elevator tower enlarged in plan and height with a clear pyramidal cap, tower windows and trim bands; cornice lettering rebuilt as a projecting sign band with thick letter bars below the parapet (not roof tabs); storefront given teal-toned display glass (accent recoloured toward the embedded-photo teal) with bold posts. Merged rear ranges remain. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: merged rear ranges in footprint. Rear range subdivision is inferred from footprint/photos; storefront lettering not modelled.

## Judge reviews

None yet — awaiting independent judge.
