---
nrhp_ref: 00000338
name: Farmers' Bank of Carson Valley
state: nevada
county: douglas
city: Minden
address: 1596 Esmeralda Ave.
gers_id: 29e4274f-85ed-4ccb-860f-1bb91f3ac3eb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.764198075
lat: 38.95284325
eave_height_m: 4.6
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000338.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000338.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000338
anchor:
  lon: -119.764198075
  lat: 38.95284325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006baa381fe8f05dc0921447d4fa7943408eed105aeaf05dc042ec4ca1f3794340beea121fe9f05dc04ee2bdb4f2794340d147cfe3e6f05dc09e0ab8e7f97943406baa381fe8f05dc0921447d4fa794340
  bbox:
  - -119.7643037
  - 38.9527193
  - -119.7640924
  - 38.9529672
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 42b896cb-b5c0-451c-a205-775676ec4ea8
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000338 — Farmers' Bank of Carson Valley

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). 1909 Italianate 1-story red-brick bank, 1488 sq ft, rectangular N-S, canted corner facade at Esmeralda/Fourth, parapet hiding roof, large storefront windows + BANK sign band (Photos 1-2). Successor bank across street is 86002264, not this.

## Match decision

score 90 point-in-footprint, margin 69.1. Chosen 29e4274f-85ed-4ccb-860f-1bb91f3ac3eb v2, 196.0 m2, dist
0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence
['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean (-119.764198075, 38.95284325),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 20.0x7.2 m
   (frame u at 64 deg) + wings/roof per evidence.
2. Openings/features: 5 front / 2 side bays,
   1 story, principal entry.
3. Materials/refinement: brick texture, palette from text/photos,
   features: parapet, sign, storefront, band; sign lettering not modelled.

Heights: eave 4.6 m, total 5.1 m (text/photos;
Overture height 6.334381103515625). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 (fix round)

Judge largest discrepancy addressed first: canted corner facade with entry + BANK sign band, parapet cornice following cant, invented rear/side grid reduced; plan-area discrepancy (1488 sq ft text vs 196 m2 footprint) flagged, footprint outline retained. Regression/detail pass: generic all-elevation grids reduced where they contradicted documented openings; window regularity/bay rhythm retained; no new silhouette features without nomination evidence. `rounds/stage-5.gltf` = `candidate.gltf` (hash-verified in run report); package rebuilt with stage 5. Still HELD pending independent re-judge; quality scores unchanged until re-judged.

## Judge reviews

# Judge review — 00000338 Farmers' Bank of Carson Valley

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 2.5, openings/bays 2.5, features 2.0, materials/color 3.0, footprint fit 3.5 (mean 2.70)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Canted corner facade at Esmeralda/Fourth — the building's identity — is missing; model is a long rectangular box with generic storefronts.

Fixes for next round:
- Cut/model canted corner with entry and BANK sign band above large storefront windows
- Parapet profile/cornice per photos; reduce invented rear/side openings
- Confirm 20.0x7.2 m plan vs 1,488 sq ft text area and footprint outline (corner cut)

Stage-5 fix applied (sculptor, not a re-judge): canted corner facade with entry + BANK sign band, parapet cornice following cant, invented rear/side grid reduced; plan-area discrepancy (1488 sq ft text vs 196 m2 footprint) flagged, footprint outline retained. Scores/verdict above remain the stage-3 gate result pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 3.5 (mean 3.10)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Canted corner and large storefronts now present but BANK sign band/entry are small at the far end; long beige box understates red-brick Italianate parapet/cornice.
