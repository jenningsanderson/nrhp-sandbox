---
nrhp_ref: 79001463
name: Lake Shore House
state: nevada
county: douglas
city: Glenbrook
address: Glenbrook Rd
gers_id: adcb6cd3-86c9-4852-8c8c-6e4db6b145e5
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.9394566
lat: 39.088333649999996
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001463.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001463.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001463
anchor:
  lon: -119.9394566
  lat: 39.088333649999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000086e49b31efc5dc06a1fe16a538b43408a9fb59121fc5dc0a6ad5b4e538b43406c13dd6921fc5dc07bc3d89d498b4340eae1708b1efc5dc03f355eba498b4340086e49b31efc5dc06a1fe16a538b4340
  bbox:
  - -119.9395489
  - 39.0881841
  - -119.9393643
  - 39.0884832
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 42b896cb-b5c0-451c-a205-775676ec4ea8
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001463 — Lake Shore House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). Lake Shore House 29x63ft9 rectangular narrow facade, wood frame shiplap, full front porch 8.5x28ft 5 beveled columns balcony, side porch 12x45ft hip roof, brick chimney front off-center, 6/6 double-hung, 3 front doors (Photo 1, LAKE sign).

## Match decision

ASSUMPTIVE <=25m: adcb6cd3 498m2 at 9.8m oversize vs 171m2 text plan (merged porch/deck/adjacent); model text dims within footprint, fit low. Chosen adcb6cd3-86c9-4852-8c8c-6e4db6b145e5 v2, 498.0 m2, dist
9.8 m, score 30.2, sources ['Esri Community Maps'], evidence
['dist 9.8m']. Anchor = footprint ring vertex-mean (-119.9394566, 39.088333649999996),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 19.4x8.8 m
   (frame u at 91 deg) + wings/roof per evidence.
2. Openings/features: 6 front / 3 side bays,
   2 stories, principal entry.
3. Materials/refinement: clapboard texture, palette from text/photos,
   features: porch, balcony, chimney, sign; sign lettering not modelled.

Heights: eave 6.4 m, total 8.6 m (text/photos;
Overture height None). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 (fix round)

Judge largest discrepancy addressed first: reoriented to text plan 8.8x19.4 m narrow facade, full front porch 2.6x8.5 m with 5 columns+balcony+LAKE sign board, side porch 3.7x13.7 m continuous hip, 3 front doors, off-centre chimney; merged-footprint flag retained. Regression/detail pass: generic all-elevation grids reduced where they contradicted documented openings; window regularity/bay rhythm retained; no new silhouette features without nomination evidence. `rounds/stage-5.gltf` = `candidate.gltf` (hash-verified in run report); package rebuilt with stage 5. Still HELD pending independent re-judge; quality scores unchanged until re-judged.

## Judge reviews

# Judge review — 79001463 Lake Shore House

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 2.5, openings/bays 2.5, features 2.0, materials/color 3.0, footprint fit 2.0 (mean 2.40)

footprintFit: 2.0
footprintProblem: true

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Oversize merged footprint (498 vs 171 m2 text plan); hip roof orientation and fragmented porch roofs lose the narrow 29 ft facade, full front porch+balcony and 12x45 ft side porch.

Fixes for next round:
- Footprint problem: model text dims but flag merged footprint/anchor unverified
- Full front porch 8.5x28 ft, 5 beveled columns, balcony; side porch hip roof continuous
- 3 front doors, 6/6 sash, off-centre front chimney, LAKE sign board

Stage-5 fix applied (sculptor, not a re-judge): reoriented to text plan 8.8x19.4 m narrow facade, full front porch 2.6x8.5 m with 5 columns+balcony+LAKE sign board, side porch 3.7x13.7 m continuous hip, 3 front doors, off-centre chimney; merged-footprint flag retained. Scores/verdict above remain the stage-3 gate result pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 3.0, openings/bays 2.5, features 3.5, materials/color 3.0, footprint fit 2.0 (mean 2.80)

footprintFit: 2.0
footprintProblem: true

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Narrow facade with full front porch/balcony and side porch improved, but side openings are sparse and merged oversize footprint (498 vs 171 m2 text plan) remains.
