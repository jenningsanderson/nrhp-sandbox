---
nrhp_ref: 86002261
name: Minden Wool Warehouse
state: nevada
county: douglas
city: Minden
address: 1615 Railroad Ave.
gers_id: 5e432b0f-a3c3-4e05-a6e4-1319f2428b79
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.7654362
lat: 38.955096125
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002261.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002261.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002261
anchor:
  lon: -119.7654362
  lat: 38.955096125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000b6366fa00f15dc05c25b3d5407a4340271cd544faf05dc0caed4dc23b7a43404bb3d4d5f8f05dc0bba3b558407a434030fa658bfff05dc0b91b446b457a43400b6366fa00f15dc05c25b3d5407a4340
  bbox:
  - -119.7656847
  - 38.9549487
  - -119.7651877
  - 38.9552435
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 42b896cb-b5c0-451c-a205-775676ec4ea8
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002261 — Minden Wool Warehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). 1915 Minden Wool Warehouse brick 7x2 bay rectangular, gable ends corbelled raking course panelled corner pilasters above roof, triple rectangular louver ventilators gable ends, belt course soldier/header, multi-light fixed + 1/1 sash brick lug sills, central entry shed porch c.1970 (Photo 1).

## Match decision

score 34.5 at 5.5m margin 32.1. Chosen 5e432b0f-a3c3-4e05-a6e4-1319f2428b79 v2, 682.3 m2, dist
5.5 m, score 34.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence
['dist 5.5m']. Anchor = footprint ring vertex-mean (-119.7654362, 38.955096125),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 36.2x16.0 m
   (frame u at -26 deg) + wings/roof per evidence.
2. Openings/features: 7 front / 2 side bays,
   2 stories, principal entry.
3. Materials/refinement: brick texture, palette from text/photos,
   features: band, pilasters, porch, vents; sign lettering not modelled.

Heights: eave 6.4 m, total 8.6 m (text/photos;
Overture height 8.182361602783203). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 (fix round)

Judge largest discrepancy addressed first: gable pitch lowered (ridge 8.6->7.9), corner pilasters rising above roof at gable ends, triple louver vents enlarged, full-length porch replaced by central entry shed porch, belt/lug-sill courses, multi-light bays. Regression/detail pass: generic all-elevation grids reduced where they contradicted documented openings; window regularity/bay rhythm retained; no new silhouette features without nomination evidence. `rounds/stage-5.gltf` = `candidate.gltf` (hash-verified in run report); package rebuilt with stage 5. Still HELD pending independent re-judge; quality scores unchanged until re-judged.

## Judge reviews

# Judge review — 86002261 Minden Wool Warehouse

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 3.0, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 3.5 (mean 3.00)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Gable roof too steep/tall for warehouse; triple louver vents and corbelled gable pilasters are token, shed porch runs along long side instead of central entry.

Fixes for next round:
- Lower gable pitch to photo; panelled corner pilasters rising above roof at gable ends
- Triple rectangular louver ventilators centred in each gable at readable scale
- 7x2 bay multi-light/1/1 sash with lug sills; central entry shed porch only

Stage-5 fix applied (sculptor, not a re-judge): gable pitch lowered (ridge 8.6->7.9), corner pilasters rising above roof at gable ends, triple louver vents enlarged, full-length porch replaced by central entry shed porch, belt/lug-sill courses, multi-light bays. Scores/verdict above remain the stage-3 gate result pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 3.5 (mean 3.20)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Lowered gable and corner pilasters above roof now read, but triple louver vents and central entry porch remain token; long walls are pale/blank.
