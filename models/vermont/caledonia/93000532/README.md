---
nrhp_ref: '93000532'
name: Riverside
state: vermont
county: Caledonia
city: Lyndonville
address: Lily Pond R. S of Lyndonville
gers_id: 858a0f5c-aa6f-4198-a58c-5ff33a0a8b70
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Bracketed belvedere,
  wraparound veranda with west return, polygonal bay, shutters and dentil/bracket cornices fix the stage-3
  missing-signature-features discrepancy; still held because the belvedere reads squat/buried against
  the photo's prominent belvedere, the main 28x32 ft Italianate block is lost in the merged 670 m2 footprint's
  hip/gable masses, and barns are not modelled.
lon: -71.99378167500001
lat: 44.51321953
eave_height_m: 7.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000532.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000532.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000532
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Bracketed belvedere,
    wraparound veranda with west return, polygonal bay, shutters and dentil/bracket cornices fix the stage-3
    missing-signature-features discrepancy; still held because the belvedere reads squat/buried against
    the photo's prominent belvedere, the main 28x32 ft Italianate block is lost in the merged 670 m2 footprint's
    hip/gable masses, and barns are not modelled.
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
footprint_problem: complex merged footprint incl. wings/veranda; barns separate/not modelled, main block
  enlarged to footprint scale
sculpt: sculpt.py
anchor:
  lon: -71.99378167500001
  lat: 44.51321953
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000767bffd599ff51c037b34c75b7414640b6a6d4809cff51c0c0b0fcf9b6414640a424da449cff51c00f400f5ab44146406e5397e79cff51c0b60eb33cb44146404b94bda59cff51c0ff3cb25eb141464080ec9a359dff51c0f909b144b14146409e0546039dff51c006627e13af414640333e82d19bff51c0fa85b24baf414640331070ad9bff51c0bfcf5db7ad414640119f854e99ff51c0e8d84125ae41464005508c2c99ff51c0f5166aa8ac4146400553286698ff51c0f5447cccac41464011a2218898ff51c0e8065449ae414640478a6df797ff51c083f92b64ae414640a0a4c00298ff51c0e2b9ade3ae41464041e43e8397ff51c095ee53faae41464018d8bedb97ff51c0b03d0edeb241464012ead8f797ff51c033c005d9b241464053f06f2b98ff51c09de05119b54146402e59709a99ff51c0afc10cd7b4414640767bffd599ff51c037b34c75b7414640
  bbox:
  - -71.9939703
  - 44.5130816
  - -71.9936226
  - 44.5134112
publishable: false
---

# 93000532 — Riverside

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 2-story hip-roofed Italianate house (1866-67) with belvedere and veranda, 2.5-story gable wing and 1.5-story gable wing east; main block 3x2 bays 28x32ft, granite foundation, clapboards (Section 7).
- Bracketed belvedere with finial and twin interior brick chimneys on shallow asphalt hip roof, central front gable dormer, dentilled box cornice, 2/2 sash with louvered shutters, polygonal bay window south front.
- Farmstead estate with barns; chosen footprint merges house+wings (670m2). Modelled as main block + west wing + east wing + veranda.

## Match decision

assumptive-nearest (1.1m) merged estate footprint. Chosen 858a0f5c-aa6f-4198-a58c-5ff33a0a8b70 score 38.9, dist 1.1m,
area 669.9m2, Overture height 10.1, name None,
evidence ['dist 1.1m']. Anchor = footprint ring vertex-mean
(-71.99378167500001, 44.51321953), never the NRHP point [-71.99389130599997, 44.513114554000026].
Footprint problem: complex merged footprint incl. wings/veranda; barns separate/not modelled, main block enlarged to footprint scale.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.2m/ridge 10.2m, belvedere to 13.4m; Overture height 10.1m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.5 (massing/roof 2.5,
openings/bays 2.5, features 2.0, materials/color
3.0, footprint fit 2.5). Largest discrepancy:
Signature bracketed belvedere, wraparound veranda and polygonal bay do not read; main block enlarged to merged 670m2 footprint so 28x32ft Italianate house is lost among hip/gable masses. Identity: assumptive-nearest (1.1m) merged estate footprint. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `uv run python sculpt.py` exit 0): Belvedere rebuilt bracketed with arched windows on all faces, hip cap and finial; wraparound veranda added across the south front with west return (decks, hip roofs, entablature, chamfered columns, rails); polygonal bay added on the south front right flank; louvered shutters, dentil/bracket cornices on further elevations and granite foundation band added. Merged-footprint scale caveat retained in footprint_problem.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
