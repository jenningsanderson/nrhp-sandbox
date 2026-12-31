---
nrhp_ref: '79001557'
name: Clemens Ranchhouse
state: new-mexico
county: socorro
city: Magdalena
address: S of Magdalena
gers_id: 65e212ff-ca8c-4375-a67e-02a4065d9a01
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.22980438
lat: 34.08424488
eave_height_m: 3.8
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001557.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001557.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001557
sculpt: sculpt.py
anchor:
  lon: -107.22980438
  lat: 34.08424488
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000020d3da34b6ce5ac0c3baf1eec80a41409737876bb5ce5ac0c3baf1eec80a4140dffdf15eb5ce5ac05517f032c30a414027124c35b3ce5ac02593533bc30a4140c8091346b3ce5ac0215b96afcb0a4140791edc9db5ce5ac08063cf9ecb0a41409160aa99b5ce5ac0c286a757ca0a414008910c39b6ce5ac0c286a757ca0a414020d3da34b6ce5ac0c3baf1eec80a4140
  bbox:
  - -107.229872
  - 34.084082
  - -107.229688
  - 34.084341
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

# 79001557 — Clemens Ranchhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photos east facade/centre/NE corner/door detail viewed. 1.5-story L-shaped cut rhyolite random-coursed ashlar, rusticated segmental arches/keystones, 20in walls, steeply pitched hip roof cross-gabled ornamental ridges, four corniced brick chimneys, gable slatted ventilators, corrugated iron roof (1934), front porch four tapered squared posts, raised back porch stone columns, five outside doors with transoms, south wing larger, faces east.

## Match decision

REASSIGNED to candidate 1 L-shaped 373.1m2 dist12.1m; top candidate 77.6m2 small rectangle is outbuilding/porch fragment, rejected by size/shape. Flagged.
Chosen GERS `65e212ff-ca8c-4375-a67e-02a4065d9a01` v4, area 373.1 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-107.22980438, 34.08424488), never the NRHP point (-107.22998284599998, 34.084348411000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.5×16.7 m frame (u at 90.7°, front E), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 3.8 m / total 6.8 m from nomination form and photo proportion.
Gaps/inference: L orientation from footprint; porch position inferred east. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Roof ridges lowered (6.4/6.8 to 5.9/6.2m); rusticated keystones added over every segmental arch and slatted ventilators given horizontal slats; porch rail/post detail kept.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Porch attached to the east face of the south wing with four tapered posts (capitals), deck and rail instead of a detached token; five transomed doors and rusticated segmental-arch windows with keystones regularly placed on the actual L-plan wall planes; slatted gable ventilators and four chimneys. Remaining: reassigned L footprint still plausible-not-certain, rear raised porch simplified.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
