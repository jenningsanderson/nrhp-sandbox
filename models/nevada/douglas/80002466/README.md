---
nrhp_ref: 80002466
name: Home Ranch
state: nevada
county: douglas
city: Minden
address: W of Minden
gers_id: cd31818b-67bf-4045-8fde-6a771a623c97
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.78967585000001
lat: 38.9486928
eave_height_m: 5.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002466.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002466.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002466
anchor:
  lon: -119.78967585000001
  lat: 38.9486928
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002c9496db87f25dc0d86c40df71794340954fea268cf25dc06c5a2904727943404784903d8cf25dc08786c5a86b794340dec83cf287f25dc0f398dc836b7943402c9496db87f25dc0d86c40df71794340
  bbox:
  - -119.7898096
  - 38.9485936
  - -119.7895421
  - 38.948792
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 42b896cb-b5c0-451c-a205-775676ec4ea8
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80002466 — Home Ranch

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). Home/Dangberg Ranch main house 1.5-story wood frame shiplap white, gable ends E/W, 1-story wings N/S (S brick masonry living room 1915-16), colonnaded screen porch E 12 Doric columns flat roof balustrade, 7-bay facade 1/1 sash, medium gable wood-shingle roof boxed cornice, 4 tall chimneys. Outbuildings not modelled.

## Match decision

score 39.0 polygon-overlap 1.00 dist 31.0m margin 9.0. Chosen cd31818b-67bf-4045-8fde-6a771a623c97 v2, 489.9 m2, dist
31.0 m, score 39.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence
['polygon-overlap 1.00 of footprint']. Anchor = footprint ring vertex-mean (-119.78967585000001, 38.9486928),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 19.0x11.0 m
   (frame u at 179 deg) + wings/roof per evidence.
2. Openings/features: 7 front / 3 side bays,
   2 stories, principal entry.
3. Materials/refinement: clapboard texture, palette from text/photos,
   features: porch, chimneys2, band; sign lettering not modelled.

Heights: eave 5.6 m, total 8.0 m (text/photos;
Overture height 5.042134761810303). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 (fix round)

Judge largest discrepancy addressed first: east colonnaded screen porch with 12 Doric columns+capitals, flat roof, kneewall, balustrade; N/S wings separated/lowered (S brick), dormers replace upper grid, 4 chimneys, 7-bay facade. Regression/detail pass: generic all-elevation grids reduced where they contradicted documented openings; window regularity/bay rhythm retained; no new silhouette features without nomination evidence. `rounds/stage-5.gltf` = `candidate.gltf` (hash-verified in run report); package rebuilt with stage 5. Still HELD pending independent re-judge; quality scores unchanged until re-judged.

## Judge reviews

# Judge review — 80002466 Home Ranch

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 2.5, openings/bays 2.5, features 2.0, materials/color 3.0, footprint fit 3.0 (mean 2.60)

footprintFit: 3.0
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Colonnaded east screen porch (12 Doric columns, flat roof, balustrade) — the facade identity — is missing; wings merge into roof mass and only 2 of 4 chimneys modelled.

Fixes for next round:
- Add east colonnaded screen porch full facade with balustrade
- Separate 1-story N/S wings (S brick masonry) from 1.5-story main block; gable ends E/W
- 7-bay facade 1/1 sash; 4 tall chimneys; white shiplap

Stage-5 fix applied (sculptor, not a re-judge): east colonnaded screen porch with 12 Doric columns+capitals, flat roof, kneewall, balustrade; N/S wings separated/lowered (S brick), dormers replace upper grid, 4 chimneys, 7-bay facade. Scores/verdict above remain the stage-3 gate result pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 3.0, openings/bays 2.5, features 3.0, materials/color 3.0, footprint fit 3.0 (mean 2.90)

footprintFit: 3.0
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: East colonnaded screen porch is only at the render edge and not legible as 12 Doric columns; wings merge into roof mass and facade sash rhythm is sparse.
