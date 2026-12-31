---
nrhp_ref: 09000817
name: Acoma Curio Shop
state: new-mexico
county: cibola
city: San Fidel
address: 1090 NM 124
gers_id: e1b0d008-3e32-4bf7-bf01-cf12713a1910
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; provisional reassignment northern building; adjacent identity
  uncertain
lon: -107.59771968333332
lat: 35.0840503
eave_height_m: 3.4
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000817.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000817.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000817
sculpt: sculpt.py
anchor:
  lon: -107.59771968333332
  lat: 35.0840503
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000007969d48d41e65ac06d173f32c28a4140675a07ac41e65ac0a30227dbc08a4140569929ad3fe65ac080fe3163c08a4140687ae46a3fe65ac043082351c38a4140c6be64e341e65ac02b7e9de5c38a4140fc8c0b0742e65ac03189c44ec28a41407969d48d41e65ac06d173f32c28a4140
  bbox:
  - -107.59778
  - 35.0839962
  - -107.5976207
  - 35.0841033
publishable: false
footprint_problem: wrong-identity
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues; provisional reassignment northern building; adjacent identity
    uncertain
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000817 — Acoma Curio Shop

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

c.1916 one-story adobe curio shop, white stucco, stepped false front hiding corrugated-metal gable roof, shed porch on square posts, two large north windows and double-door entry with transom, rear storage room.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 1: GERS `e1b0d008-3e32-4bf7-bf01-cf12713a1910` v4, score 26.9, dist 13.1 m, area 128.2 m², sources Microsoft ML Buildings.

Provisional reassignment: candidate 1 is the northern building nearest NM 124, its centroid sits at the NRHP point and its irregular plan can include porch/rear room; rejected candidate 0, the clean rectangle farther south from the highway, despite its higher score.

Anchor = primary footprint ring vertex-mean (-107.59771968333332, 35.0840503), never the NRHP point
(-107.59791040999994, 35.08404293800004).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at -8° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 3.4 m / total 5.9 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Adjacent-building identity is provisional; stepped false front is too tall/slab-like and blue sign band replaces painted lettering.

Stage-5 changes: false front lowered/stepped with shoulders; sign and east-wall painted lettering as raised bars; rear storage room; white stucco, corrugated-metal roof colour. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: IDENTITY FLAG (not forced): footprint identity remains provisional/wrong-identity per re-judge; no footprint change and no identity claim strengthened. Within that footprint, the dominating blue sign band is covered by a pale painted panel with smaller dark lettering, gable ridge lowered so the false front dominates, and porch posts/windows/double door enlarged. Judge should treat identity as unresolved regardless of legibility. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: ambiguous adjacent building; identity provisional. Adjacent-building identity remains provisional; east-wall painted lettering not modelled.

## Judge reviews

None yet — awaiting independent judge.
