---
nrhp_ref: '82003329'
name: Gutierrez House
state: new-mexico
county: socorro
city: Magdalena
address: 3rd and Popular Sts.
gers_id: b0d3cb9a-272f-4ba6-9b7d-5ecd4fc5ac2a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.23867402
lat: 34.11665217
eave_height_m: 3.8
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003329.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003329.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003329
sculpt: sculpt.py
anchor:
  lon: -107.23867402
  lat: 34.11665217
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005927785446cf5ac01ad533cef00e4140767c6aab48cf5ac0f7329b11ef0e4140537b116d47cf5ac0057d337bea0e414095a4219944cf5ac0b130e994ec0e414030ab668c45cf5ac0c7f07d16f00e41409b8ccf0946cf5ac03edf60b9ef0e41405927785446cf5ac01ad533cef00e4140
  bbox:
  - -107.2388104
  - 34.1165308
  - -107.2385619
  - 34.1167238
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003329 — Gutierrez House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Text PDF NOT digitized; description from Block 18 sheet in 82003333 text (#94) + photo Third/Poplar viewed. NE corner Third/Poplar, 1.5-story rectangular gable roof, stone walls/foundation now stuccoed, wood porch across front partly enclosed, fishscale gable ends, centre front door oval window top/side lights, double-hung flat brick arches brick sills, side bay window, rear gabled dormer.

## Match decision

REASSIGNED to candidate 1 named 'Gutierrez House' exact 284.3m2 dist81.7m; thin split footprints near NRHP point rejected. Wikipedia coord 34.11667,-107.23861 at named footprint. Flagged.
Chosen GERS `b0d3cb9a-272f-4ba6-9b7d-5ecd4fc5ac2a` v2, area 284.3 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-107.23867402, 34.11665217), never the NRHP point (-107.23951428099997, 34.11708488700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.5×17.0 m frame (u at 24.0°, front S), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 3.8 m / total 6.8 m from nomination form and photo proportion.
Gaps/inference: Own text not digitized; cross-ref sheet used. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Roof ridge lowered 6.8 to 6.0m with tighter overhang; openings enlarged (1.05 to 1.35m) and side/rear walls densified to three windows each.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Oval-window centre door with sidelights on the front plane, side bay window prism on the east wall, fishscale gable fields with gable windows, and a front porch partly enclosed with glazed panels; regular windows on actual wall planes. Remaining: own nomination text not digitized (cross-reference sheet used), fishscale as coloured field.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
