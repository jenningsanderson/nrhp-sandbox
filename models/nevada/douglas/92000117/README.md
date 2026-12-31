---
nrhp_ref: 92000117
name: Douglas County High School
state: nevada
county: douglas
city: Gardnerville
address: 1477 US 395
gers_id: c4653e2e-d883-4fa3-bdba-fd3bfa25a2b7
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.7514603875
lat: 38.9437784375
eave_height_m: 6.2
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000117.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000117.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000117
anchor:
  lon: -119.7514603875
  lat: 38.9437784375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c3a27d071af05dc06523c621d17843408c3e30911cf05dc0689192c3cc7843405f28603b18f05dc0069c4aabc6784340ad58b21916f05dc09807fa55ca78434071c79bfc16f05dc01b289595cb784340d86a6a3414f05dc08484285fd0784340d74a8d7516f05dc04cef2c8bd3784340233b25d618f05dc0baf94674cf784340c3a27d071af05dc06523c621d1784340
  bbox:
  - -119.7517436
  - 38.9435629
  - -119.7512332
  - 38.9439558
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 42b896cb-b5c0-451c-a205-775676ec4ea8
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000117 — Douglas County High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). 1915 DeLongchamps Neo-Classical 1-story masonry high school, brick flat roof low parapet concrete cap, galvanized dentiled cornice entablature, soldier courses, central projecting pavilion S terra-cotta Doric columns open concrete stair, 1/1 sash basement windows, paired central doors transom (Photo 1).

## Match decision

score 113.7 point-in-footprint polygon-overlap 0.79 (now Carson Valley Museum). Chosen c4653e2e-d883-4fa3-bdba-fd3bfa25a2b7 v1, 897.5 m2, dist
0.0 m, score 113.7, sources ['OpenStreetMap'], evidence
['point-in-footprint', 'dist 0.0m', 'polygon-overlap 0.79 of footprint']. Anchor = footprint ring vertex-mean (-119.7514603875, 38.9437784375),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 27.8x34.8 m
   (frame u at -42 deg) + wings/roof per evidence.
2. Openings/features: 7 front / 5 side bays,
   1 story, principal entry.
3. Materials/refinement: brick texture, palette from text/photos,
   features: parapet, portico4, band, steps, pilasters; sign lettering not modelled.

Heights: eave 6.2 m, total 6.9 m (text/photos;
Overture height None). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 (fix round)

Judge largest discrepancy addressed first: plan reoriented long-axis to street, central projecting pavilion with terra-cotta Doric columns+capitals, paired doors+transom, open concrete stair, dentiled cornice/entablature, soldier course, basement windows, concrete parapet cap. Regression/detail pass: generic all-elevation grids reduced where they contradicted documented openings; window regularity/bay rhythm retained; no new silhouette features without nomination evidence. `rounds/stage-5.gltf` = `candidate.gltf` (hash-verified in run report); package rebuilt with stage 5. Still HELD pending independent re-judge; quality scores unchanged until re-judged.

## Judge reviews

# Judge review — 92000117 Douglas County High School

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 3.0, footprint fit 3.5 (mean 2.80)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Model is near-square/deep vs photo's long low school; central projecting pavilion with terra-cotta Doric columns and open stair is displaced/token, basement windows absent.

Fixes for next round:
- Verify plan orientation: long axis parallel to street, pavilion centred on south facade
- Terra-cotta Doric columns, open concrete stair, paired central doors+transom
- Dentiled galvanized cornice/entablature, soldier courses, basement windows, low parapet concrete cap

Stage-5 fix applied (sculptor, not a re-judge): plan reoriented long-axis to street, central projecting pavilion with terra-cotta Doric columns+capitals, paired doors+transom, open concrete stair, dentiled cornice/entablature, soldier course, basement windows, concrete parapet cap. Scores/verdict above remain the stage-3 gate result pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 2.5, openings/bays 2.5, features 3.0, materials/color 3.0, footprint fit 3.5 (mean 2.90)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Central pavilion/Doric columns/open stair are token at the far edge under a huge dark flat-roof slab; basement windows and long low school rhythm remain weak.
