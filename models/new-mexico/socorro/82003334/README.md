---
nrhp_ref: '82003334'
name: MacTavish House
state: new-mexico
county: socorro
city: Magdalena
address: Elm St.
gers_id: 20153d77-c2c9-4eda-8a4d-4f87de03ef3e
overture_version: 1
status: finished
held_reason: null
lon: -107.2435733
lat: 34.11413145
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003334.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003334.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003334
sculpt: sculpt.py
anchor:
  lon: -107.2435733
  lat: 34.11413145
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a70b0cb496cf5ac0984572439d0e4140f98d65b098cf5ac09e7eabd09b0e4140caf55be097cf5ac059c4b0c3980e4140967840d994cf5ac0c9e9ebf99a0e4140e340fe8895cf5ac02c616d8c9d0e4140c53bc09396cf5ac04bc2cfc99c0e4140a70b0cb496cf5ac0984572439d0e4140
  bbox:
  - -107.2436944
  - 34.114037
  - -107.24346
  - 34.114183
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003334 — MacTavish House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo view west viewed. West side Oak/Elm between Third/Fourth, two-story wood frame stone foundation Queen Anne, complex hip roof corner tower projecting gable wings elaborate brick chimneys, polygonal three-story tower conical roof, wood double-hung leaded glass front/tower, side bay, stained glass dining, two-story front veranda Doric columns spindle balustrade denticulated cornice, clapboard light/dark details (later aluminum siding, verandas enclosed).

## Match decision

REASSIGNED to candidate 1 named 'MacTavish House' exact 198.5m2 dist64.5m; 'MacTavish/Blackburn House' candidate is older house next door (walking tour), unnamed near footprint rejected. Wikipedia 302 Elm coord at named footprint. Flagged.
Chosen GERS `20153d77-c2c9-4eda-8a4d-4f87de03ef3e` v1, area 198.5 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-107.24357330, 34.11413145), never the NRHP point (-107.24431862699998, 34.11429220700006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.7×11.3 m frame (u at 23.7°, front E), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 6.6 m / total 9.8 m from nomination form and photo proportion.
Gaps/inference: Tower round approx of polygonal; enclosed veranda modelled open. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Roof planes eased (hip 9.4 to 8.9m, wing gables lowered), leaded-glass accent panels and a second dentil row added, cornice band deepened.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Complex Queen Anne roof broken up with projecting gable wings front and side over the hip, larger polygonal tower with conical roof and leaded windows at three levels, wider two-story front veranda with Doric columns and spindle rails at both levels, denticulated cornice with dentil row, side bay, and regular windows on actual walls. Remaining: veranda enclosure/aluminum siding era not modelled, leaded glass as accent panes.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
