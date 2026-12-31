---
nrhp_ref: '84000573'
name: Old Clovis Post Office
state: new-mexico
county: curry
city: Clovis
address: 4th and Mitchell Sts.
gers_id: 8a90d587-e006-49d3-89aa-3d4c3a07a1d0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.2175265375
lat: 34.40251208125
eave_height_m: 8.0
total_height_m: 9.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000573.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000573.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000573
sculpt: sculpt.py
anchor:
  lon: -103.2175265375
  lat: 34.40251208125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000006f9ae381edcd59c0fe3beccf8f334140a28790a9f1cd59c09900b2c68f334140250a88a4f1cd59c0a2934a1d89334140f6b93544f0cd59c061d2ce1f8933414050bd7f3df0cd59c0063065e08033414044fb58c1efcd59c09aef3be18033414085bcd4beefcd59c060110d9c7d334140e66e21d9edcd59c049cf3ea07d334140e05229d1edcd59c0c50f841a743341404dd30c4ee9cd59c0bf0a9524743341407d6eb257e9cd59c08fa3def87f3341403d8e3056e5cd59c0f4de180280334140794abd5de5cd59c07e479e35893341409de1bceee3cd59c03d86223889334140f7fb0ffae3cd59c0b82e466e973341404b372e88edcd59c030794d59973341406f9ae381edcd59c0fe3beccf8f334140
  bbox:
  - -103.2178749
  - 34.4019807
  - -103.2170369
  - 34.4030588
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000573 — Old Clovis Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

1931 two-story main rectangle with smaller one-story rear loading rectangle, sandstone basement/podium, tan textured brick, truncated hipped French-tile roof, wide coffered eaves/dentils, arched portico with sandstone trim and iron lamps, 8/8 windows with sidelights/fanlights, end-bay 4/4 windows and relief panels.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 0: GERS `8a90d587-e006-49d3-89aa-3d4c3a07a1d0` v2, score 19.9, dist 20.1 m, area 6107.5 m², sources OpenStreetMap, Microsoft ML Buildings.

Nearest merged complex, 20.1 m. Rejected candidate 1, a shallow 29.2x11.2 m rectangle too shallow for main-plus-rear plan; historic building modelled as southeast subset of merged footprint, provisional.

Anchor = primary footprint ring vertex-mean (-103.2175265375, 34.40251208125), never the NRHP point
(-103.21683703199994, 34.40273661500004).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 0° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 8.0 m / total 11.2 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Historic subset position in huge merged library footprint is provisional; arched portico, sandstone podium, coffered eaves/dentils absent, roof too steep/red.

Stage-5 changes: truncated hip roof lowered with wider overhang and muted French-tile colour; sandstone podium band; arched portico openings with entablature, steps and lamps; dentil row and wide eave; relief panels; end/rear windows; tan brick. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Arched portico rebuilt at full scale: deeper projecting entablature on larger columns, three tall arched openings with pale surrounds behind it, coffered eave projected with dentil row, relief panels enlarged, and the historic block subdivided from the merged footprint by a clear podium/cornice break and end pilasters. Historic-subset position in merged footprint remains provisional. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: huge merged footprint; historic subset location provisional. Subset position within merged library complex is provisional and needs judge/field check.

## Judge reviews

None yet — awaiting independent judge.
