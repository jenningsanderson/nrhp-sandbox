---
nrhp_ref: '91000030'
name: House at 405 Park Street
state: new-mexico
county: socorro
city: Socorro
address: 405 Park St.
gers_id: b90f147b-feec-42da-b4cd-d64d3449a939
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.89421053
lat: 34.05458842
eave_height_m: 3.8
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000030.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000030.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000030
sculpt: sculpt.py
anchor:
  lon: -106.89421053
  lat: 34.05458842
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000006608113ab95ac07eb1529cfe06414040a8e6cd3cb95ac0ef9a4649fe0641402821fd9b3cb95ac0091dcfc2f906414066bbe76539b95ac07aec1d24fa064140adc66d8f39b95ac0960dc6e3fd06414030eaa4083ab95ac01f95acd4fd064140006608113ab95ac07eb1529cfe064140
  bbox:
  - -106.8943362
  - 34.0544971
  - -106.8941283
  - 34.0546451
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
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

# 91000030 — House at 405 Park Street

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo east facade viewed. One-story hip-roof interlocking concrete block cast design, porch inset under main roof across north half east main facade two square posts low block wall, low gable dormer centre main facade, large single-hung window leaded squares/diamonds upper flanked double-hung many-pane tops, south large window similar, two square windows under dormer, north two fixed many-pane, rear shed addition, washhouse/garage outbuildings.

## Match decision

REASSIGNED to candidate 1 'Keith House' 270.8m2 dist15m south, adjacent to Vigil 407 Park (this is 405 Park); top 'Socorro Public Library' 637.6m2 rejected as library building. Provisional, flagged.
Chosen GERS `b90f147b-feec-42da-b4cd-d64d3449a939` v2, area 270.8 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-106.89421053, 34.05458842), never the NRHP point (-106.89403471799994, 34.054731934000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.1×15.3 m frame (u at 4.1°, front E), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 3.8 m / total 6.0 m from nomination form and photo proportion.
Gaps/inference: Identity provisional; leaded glass simplified. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Hip roof flattened/shrunk (ridge 6.0 to 5.35m, larger inset), dormer enlarged, leaded panels given mullion strips, rear shed demoted.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Inset porch confined to the north half of the east facade (two square posts, low block wall, slab under the eave) instead of a full-front veranda; centre gable dormer; large leaded windows with leaded upper panels on east and south facades flanked by regular windows. Remaining: identity provisional (Keith House candidate), leaded pattern as accent panel.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
