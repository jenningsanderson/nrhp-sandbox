---
nrhp_ref: 01000586
name: Gale, Lena N., Cabin
state: nevada
county: douglas
city: Zephyr Cove
address: 726 Cedar St.
gers_id: b70d5e34-c36f-45d8-90b3-d697301d30f8
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.94993935
lat: 39.00349815
eave_height_m: 3.0
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000586.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000586.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000586
anchor:
  lon: -119.94993935
  lat: 39.00349815
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003f04b05ccafc5dc0e35c797f72804340922ae510ccfc5dc0bef0efd8748043403eb32440cdfc5dc0d17bbec172804340eb8cef8bcbfc5dc0f6e74768708043403f04b05ccafc5dc0e35c797f72804340
  bbox:
  - -119.9500275
  - 39.0034304
  - -119.9498512
  - 39.0035659
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 42b896cb-b5c0-451c-a205-775676ec4ea8
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000586 — Gale, Lena N., Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). 1940 Rustic 1-story peeled pine-log cabin, granite foundation, steep side-gable brown shingle roof enclosing loft, saddle-notched corners, casements with window boxes, full-width log porch N gable end, west deck, gabled dormer (Photos 1-2).

## Match decision

ASSUMPTIVE <=25m: b70d5e34 113.7m2 at 19.6m chosen by cabin size; rejected 66179f91 297.2m2 12-vert complex at 18.3m as oversize/merged. Chosen b70d5e34-c36f-45d8-90b3-d697301d30f8 v1, 113.7 m2, dist
19.6 m, score 20.4, sources ['Esri Community Maps'], evidence
['dist 19.6m']. Anchor = footprint ring vertex-mean (-119.94993935, 39.00349815),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 11.0x8.5 m
   (frame u at -41 deg) + wings/roof per evidence.
2. Openings/features: 3 front / 2 side bays,
   1 story, principal entry.
3. Materials/refinement: clapboard texture, palette from text/photos,
   features: porch, dormer, chimney, brackets; sign lettering not modelled.

Heights: eave 3.0 m, total 5.4 m (text/photos;
Overture height None). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 (fix round)

Judge largest discrepancy addressed first: full-width log porch on gable end + west deck, saddle-notched corners, granite foundation, casements with window boxes, roof ridge lowered 5.4->5.0; assumptive match flagged unverified. Regression/detail pass: generic all-elevation grids reduced where they contradicted documented openings; window regularity/bay rhythm retained; no new silhouette features without nomination evidence. `rounds/stage-5.gltf` = `candidate.gltf` (hash-verified in run report); package rebuilt with stage 5. Still HELD pending independent re-judge; quality scores unchanged until re-judged.

## Judge reviews

# Judge review — 01000586 Gale, Lena N., Cabin

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 2.5, openings/bays 2.5, features 2.0, materials/color 2.5, footprint fit 2.5 (mean 2.40)

footprintFit: 2.5
footprintProblem: true

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Steep roof overwhelms the cabin and full-width log porch on the north gable end is not readable; log construction reads as clapboard, assumptive match at 19.6 m.

Fixes for next round:
- Verify match identity (assumptive, rejected larger complex) before refining
- Full-width log porch + west deck; peeled-log texture, saddle-notched corners, granite foundation
- Casements with window boxes; gabled dormer at photo scale; brown shingle roof pitch from photo

Stage-5 fix applied (sculptor, not a re-judge): full-width log porch on gable end + west deck, saddle-notched corners, granite foundation, casements with window boxes, roof ridge lowered 5.4->5.0; assumptive match flagged unverified. Scores/verdict above remain the stage-3 gate result pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 2.5, openings/bays 2.5, features 3.0, materials/color 2.5, footprint fit 2.5 (mean 2.60)

footprintFit: 2.5
footprintProblem: true

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Full-width porch posts now read, but steep roof still overwhelms the cabin, log construction/saddle-notching and casements are largely hidden, and match remains assumptive.
