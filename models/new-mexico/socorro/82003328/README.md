---
nrhp_ref: '82003328'
name: Bank of Magdalena
state: new-mexico
county: socorro
city: Magdalena
address: 1st and Main Sts.
gers_id: c64064e1-cfb3-4d68-9a43-80894309cbf4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.24407647
lat: 34.11766358
eave_height_m: 4.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003328.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003328.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003328
sculpt: sculpt.py
anchor:
  lon: -107.24407647
  lat: 34.11766358
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f8c610009ccf5ac063a8d4360f0f41400f62670a9dcf5ac05bd9f456130f4140ad7598e5a1cf5ac09945cdfc0f0f4140603aaddba0cf5ac00c55d6db0b0f4140f8c610009ccf5ac063a8d4360f0f4140
  bbox:
  - -107.2442564
  - 34.1175494
  - -107.2438965
  - 34.1177777
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003328 — Bank of Magdalena

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo view NE viewed. NE corner First/Main, one-story flat-roof red brick, ornamental brick arches/cornice parapets, corbeled brick rows concrete-capped parapet BANK signs breaking parapet, Main facade corbeled arches, corner diagonal door flanked plate-glass display windows topped off-center round-arch windows, First St segmental-arch windows, northern section three offices round-arch doors segmental windows transoms, pilasters.

## Match decision

Top candidate 'Market Place' 447.6m2 is merged footprint also claimed by Main Street Commercial Building (82003336); Bank modelled as southern/larger portion (boundary 25x15m), shared GERS flagged. Depot claim on same footprint rejected.
Chosen GERS `c64064e1-cfb3-4d68-9a43-80894309cbf4` v2, area 447.6 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-107.24407647, 34.11766358), never the NRHP point (-107.24386021999999, 34.117456326000024).

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.6×15.1 m frame (u at 22.5°, front W), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 4.6 m / total 5.6 m from nomination form and photo proportion.
Gaps/inference: Merged footprint portion approximate; BANK lettering as sign band only. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Shared merged portion split: corner bank block (west 12.8m of the portion) kept full height with its parapet/signs, far remainder demoted to a low plain trim annex (3.4m) so the small corner bank reads; portion/GERS unchanged.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Openings moved onto the Bank portion's actual walls (Main St +v facade corbeled arches and plate glass, First St -u segmental arches and plate glass, pilasters); corner diagonal door on a chamfer face; corbeled parapet rows and concrete cap on the portion only (no full-footprint frame); BANK sign panels breaking the parapet on both streets with letter ticks and a vertical blade sign at the corner as geometry. Remaining: shared merged GERS portion approximate as instructed, lettering as ticks.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
