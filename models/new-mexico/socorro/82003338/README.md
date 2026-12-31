---
nrhp_ref: '82003338'
name: Salome Warehouse
state: new-mexico
county: socorro
city: Magdalena
address: 1st St.
gers_id: e1041c49-e41f-4607-bd4f-60d5af9b740e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.24559075
lat: 34.116372
eave_height_m: 4.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003338.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003338.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003338
sculpt: sculpt.py
anchor:
  lon: -107.24559075
  lat: 34.116372
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001eb0613cb9cf5ac0c6e1ccafe60e4140d1d09a7ab8cf5ac0b69cf0b7e20e41407f092648b6cf5ac0c74961dee30e4140cce8ec09b7cf5ac0d78e3dd6e70e41401eb0613cb9cf5ac0c6e1ccafe60e4140
  bbox:
  - -107.2456809
  - 34.1162939
  - -107.2455006
  - 34.1164501
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003338 — Salome Warehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Own Text+Photos NOT digitized; substitute Salome sheet in 82003337 + its warehouse photo viewed. North side First across from store, 1.5-story stuccoed adobe metal gable roof, two gabled dormers one each side, brick chimney, metal false front three sections centre tallest, centre double door transoms, newer door/fixed window left smaller right, two double-hung above, side double-hung, NW wood loading dock, rear storage barns non-contributing.

## Match decision

REASSIGNED to candidate 1 unnamed 182.4m2 north side First dist11.7m; top e3b142c2 named footprint is MacDonald half east, rejected. Provisional, flagged.
Chosen GERS `e1041c49-e41f-4607-bd4f-60d5af9b740e` v4, area 182.4 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-107.24559075, 34.11637200), never the NRHP point (-107.24573253399996, 34.116520442000024).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.1×13.0 m frame (u at -72.4°, front S), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 4.6 m / total 7.2 m from nomination form and photo proportion.
Gaps/inference: Own PDFs not digitized; footprint shorter than boundary 10x40m. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: False front raised (centre 7.0 to 7.65m, sides to 6.55m) with larger sign panel, dormers enlarged, side/rear windows densified and widened.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Metal false front rebuilt in three sections with centre tallest and trim caps, sign panel with letter ticks, centre double door with flanking door/window and two windows above on the front plane; gabled dormers seated on both roof slopes; loading dock with deck/canopy/posts. Remaining: own nomination not digitized (substitute sheet/photo), footprint shorter than the 10x40 m boundary, false-front metal as accent material.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
