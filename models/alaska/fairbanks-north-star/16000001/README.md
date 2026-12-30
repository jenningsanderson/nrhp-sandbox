---
nrhp_ref: '16000001'
name: St. Matthew's Episcopal Church
state: alaska
county: Fairbanks North Star
city: Fairbanks
address: 1029 1st Ave.
gers_id: 2a105166-6894-4876-95b1-cae44cb18642
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -147.73079901111112
lat: 64.84569965555555
eave_height_m: 4.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000001.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000001.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000001
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: 0e8b06e9
  rejudge_agent: 3ce678a7-b133-4b50-b2c9-e302124a650b
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -147.73079901111112
  lat: 64.84569965555555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a00000004882760607762c0248ff17222365040a40689a3617762c0c4b12e6e23365040acc8e880647762c0194630c420365040e7954627667762c06d4ac33a1f3650409ba84a00637762c0214322c81c3650408d7f9f71617762c01a0ae93a1e365040d190966f627762c0bbe70a001f365040e01e3af3617762c0f62dce731f365040477cddd8627762c0013510262036504004882760607762c0248ff17222365040
  bbox:
  - -147.7312199
  - 64.8455067
  - -147.7305146
  - 64.8459125
publishable: false
---

# 16000001 - St. Matthew's Episcopal Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed; Photos NOT DIGITIZED)

- Log walls, cement foundation, wood-shingle roof; 'steeply pitched gabled roof'; 'gable end of the primary elevation has diagonal logs in the gable'; passageway walls/ceiling stained shiplap
- Photos PDF not digitized; 1030 Second Avenue

## Match decision

point-in-footprint 610.6m2/44.7x27.8m merged church complex; documented log church with steep gable wood-shingle roof modeled inside; Photos NOT DIGITIZED, Text read
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: log nave steep gable + entry/passageway block.
2. Openings: nave windows, gable door + gothic window.
3. Materials: log walls, wood shingles, gable cross.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.5, 0.4, 0.29, 1], roof [0.42, 0.36, 0.3, 1], accent [0.2, 0.16, 0.12, 1], texture log. Eave 4.6m, total 10.2m.

## Gaps

- Merged complex footprint: church size/position estimated from type + text, no photos; diagonal gable logs shown as accent band only

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

Diagonal gable logs modeled as chevron strips on east gable, log cross above paired vestibule doors, log courses.

Not addressed / residual: Photos not digitized; 610.6 m² merged church-complex footprint — church position/size within complex estimated.

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-big`.

## Judge reviews

Independent judge 186a4403 scored stage 3 3.5/3.5/3/3.5/2.5 = 3.20, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-big`.
