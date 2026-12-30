---
nrhp_ref: 97001301
name: McGill Drug Store
state: nevada
county: white_pine
city: McGill
address: 11 4th St.
gers_id: c41d23d3-f72c-4310-abf4-f5eb9fc7079a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.77869927500001
lat: 39.404544525
eave_height_m: 4.2
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001301.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001301.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001301
anchor:
  lon: -114.77869927500001
  lat: 39.404544525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000223c35f2d4b15cc030078bd4c5b343405e126745d4b15cc0162f1686c8b34340c1583a7ad7b15cc039ffc066cab34340fde31824d8b15cc0be175fb4c7b34340223c35f2d4b15cc030078bd4c5b34340
  bbox:
  - -114.7788172
  - 39.4044748
  - -114.778581
  - 39.4046143
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 4ebc4abd-c5a7-48c2-9289-ea4e9dcbc2d1
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001301 — McGill Drug Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). McGill Drug Store rectangular wood-frame vernacular commercial, corrugated steel walls N/S/E + shallow gable corrugated roof, concrete foundation, false front W aluminum siding 1962 shed addition N, corrugated awning, oval Rexall neon sign, recessed entry display windows, brick chimney E, cement-block furnace addition rear (Photos 1-2).

## Match decision

score 110 point-in-footprint name-sim 0.80 McGill Drugstore Museum. Chosen c41d23d3-f72c-4310-abf4-f5eb9fc7079a v2, 176.0 m2, dist
0.0 m, score 110.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence
['point-in-footprint', 'dist 0.0m', "name-sim 0.80 'McGill Drugstore Museum'"]. Anchor = footprint ring vertex-mean (-114.77869927500001, 39.404544525),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 16.5x9.1 m
   (frame u at 159 deg) + wings/roof per evidence.
2. Openings/features: 3 front / 4 side bays,
   1 story, principal entry.
3. Materials/refinement: stucco texture, palette from text/photos,
   features: falsefront, sign, storefront, chimney; sign lettering not modelled.

Heights: eave 4.2 m, total 5.6 m (text/photos;
Overture height 3.685206651687622). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 fix (2026-12-30, per JUDGE.md)

False front rebuilt as full-width west parapet wall (aluminum siding); shallow corrugated gable; corrugated (metal) texture/colour on walls and roof; corrugated awning, recessed offset entry between display windows, oval sign at scale, 1962 north shed addition and rear cement-block furnace addition, exterior brick chimney; red generic windows removed.

Same-agent regression/detail check (not independent, no new scores): stage-5 render compared with stage-3; window regularity/bay rhythm and silhouette details checked against nomination text; no generic all-elevation grid reintroduced, no regular windows made irregular. Status remains held pending independent re-judge.

## Judge reviews

# Judge review — 97001301 McGill Drug Store

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 2.5, openings/bays 2.5, features 2.0, materials/color 2.0, footprint fit 4.0 (mean 2.60)

footprintFit: 4.0
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: False front renders as a thin fin and shallow gable is too steep; corrugated steel walls/roof, awning and oval Rexall sign are not conveyed (stucco texture, red windows).

Fixes for next round:
- Build false front as full-width parapet wall on west with aluminum siding; shallow corrugated gable
- Corrugated texture/colour on N/S/E walls and roof; corrugated awning, recessed entry+display windows
- Oval sign (no lettering needed) at correct scale; 1962 shed addition north, furnace addition rear

## Stage-5 fix (2026-12-30)

False front rebuilt as full-width west parapet wall (aluminum siding); shallow corrugated gable; corrugated (metal) texture/colour on walls and roof; corrugated awning, recessed offset entry between display windows, oval sign at scale, 1962 north shed addition and rear cement-block furnace addition, exterior brick chimney; red generic windows removed.

Regression/detail pass by the fixing agent (same-agent, labelled as such; NOT an independent re-judge and no new scores claimed): stage-5 candidate rendered and compared with stage 3 for over-complication/regression, window regularity and silhouette details. Verdict remains **HELD** pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 3.0, openings/bays 2.5, features 3.0, materials/color 3.0, footprint fit 4.0 (mean 3.10)

footprintFit: 4.0
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: False front and shallow corrugated gable improved, but awning, recessed entry/display windows and oval Rexall sign are not legible; red chimney is a wrong accent.
