---
nrhp_ref: '82003331'
name: Hilton House
state: new-mexico
county: socorro
city: Magdalena
address: US 60
gers_id: c79abb96-e936-4156-b250-df763cdb7d57
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.23307099
lat: 34.12019504
eave_height_m: 4.0
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003331.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003331.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003331
sculpt: sculpt.py
anchor:
  lon: -107.23307099
  lat: 34.12019504
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007bd80b05ecce5ac0917bbaba630f414005357c0bebce5ac05ed6c4025f0f4140d6cd2099e9ce5ac0b7ed7bd45f0f4140bed06dd3e9ce5ac0106157ee600f4140416d0a1ae9ce5ac0bcec3257610f4140112bed1eeace5ac090b70144660f41400432e0d1ebce5ac0a2b2614d650f41408d74ab8cebce5ac03ed983ff630f41407bd80b05ecce5ac0917bbaba630f4140
  bbox:
  - -107.2331555
  - 34.120087
  - -107.2329774
  - 34.1203084
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003331 — Hilton House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo view SW viewed. East edge town terraced hill, 1.5-story brick hip roof, gable extension front, gabled dormers each side aluminum siding, wood double-hung segmental arches brick sills, front broad fixed pane stained-glass panel flanked double-hung under one arch, segmental doorway transom oval-window door, front extension diagonal corners, veranda north/east classicized posts, rear porch enclosed.

## Match decision

Candidate 0 named 'Hilton House' exact 247.8m2 dist116.5m (NRHP point west in town); nearer 415.9m2 unnamed rejected by name+hilltop size. Flagged.
Chosen GERS `c79abb96-e936-4156-b250-df763cdb7d57` v2, area 247.8 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-107.23307099, 34.12019504), never the NRHP point (-107.23419154899995, 34.12078846500003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.5×12.9 m frame (u at 109.0°, front E), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 4.0 m / total 7.0 m from nomination form and photo proportion.
Gaps/inference: Terrace/retaining wall not modelled. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Hip roof flattened and shrunk (ridge 6.3 to 5.7m, larger inset), dormers enlarged, terrace steps added at the veranda so the hilltop silhouette is less slab-like.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Hip roof lowered so it no longer dominates; front gable extension with diagonal corners (prism) carrying the broad stained-glass panel flanked by double-hung windows under arches; veranda attached wrapping front and north sides with posts/rails instead of detached at the rear; segmental-arch windows regular on main walls, gabled dormers both slopes. Remaining: terrace/hill not modelled, stained glass as accent arch panel.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
