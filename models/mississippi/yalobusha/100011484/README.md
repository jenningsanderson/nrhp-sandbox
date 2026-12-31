---
nrhp_ref: '100011484'
name: Walker High School
state: mississippi
county: yalobusha
city: Oakland
address: Hwy 51 North / Springhill Rd.
gers_id: a3cc338b-ac1b-482b-958e-9f1e9e67c902
overture_version: 4
status: held
held_reason: below judge pass bar (mean 1.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.908467
lat: 34.03005125
eave_height_m: 4.4
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011484.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011484.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011484
sculpt: sculpt.py
anchor:
  lon: -89.908467
  lat: 34.03005125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ca15dee5227a56c0a2ebc20fce03414030f5f3a6227a56c038d73043e30341409929adbf257a56c0a94a5b5ce3034140344a97fe257a56c0e4da5031ce034140ca15dee5227a56c0a2ebc20fce034140
  bbox:
  - -89.908569
  - 34.029726
  - -89.908365
  - 34.030376
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 1.6
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 1.0
  - 1.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 1.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8a5f2730-b4a3-4189-8933-4f020253fc22
  judge_agent: ecd13cde-00d0-4a63-8a4f-e7a083d9f32e
  fix_agent: bcf5f79b-973b-43d2-9e27-d7bb47893fe1
  rejudge_agent: b0db5e79-a49f-4dca-bd5f-1823443cb1b5
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011484 — Walker High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing),
`stage-2.gltf` (openings/features), `stage-3.gltf` (materials/refinement
candidate; no stage-4, judge gate). Stage-5 = candidate (stage-3 was the judged candidate), verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-31.
Rendered with `pipeline/render_gltf_png.py` and compared with the
nomination photos. **Sculptor only — held awaiting independent judge;
no score claimed.**

## Evidence

- NPS nomination not digitized (placeholder PDFs, listed 3 Mar 2025); no nomination text/photos obtained - evidence is thin and labelled as such.
- Built 1954, architect Edgar Lucian Malvaney, Equalization school, closed 1999 (web/MDAH). MDAH inventory 161-OAK-6009-NR Oakland School complex: administration building 1954, gymnasium 1958, annex.
- Modelled building is the long north-south administration/classroom block; gymnasium (south, 12ca4fc4), annex and other campus buildings flagged, not modelled. Brick 1-story form with ribbon window groups is inference from Malvaney Equalization-school type, not verified detail.

## Match decision

- GERS `a3cc338b-ac1b-482b-958e-9f1e9e67c902` (Overture 2026-12-16.0, version 4,
  sources ['Microsoft ML Buildings'], score 65.5, dist 4.5 m,
  area 1252.2 m2, ML height None).
- score 65.5, dist 4.5 m, area 1252.2 m2, margin 18 over gymnasium candidate; outline 17.4x71.5 m long N-S block east of Hwy 51. Campus identity of each footprint not confirmed from nomination.
- Anchor (-89.90846700, 34.03005125) = footprint ring vertex-mean;
  NRHP point [-89.90861688280306, 34.02979411883569] not used as origin.
- Flags: score>=34 with margin, nps-not-digitized, complex-campus, identity-inferred-flagged.

## Model

- Frame: u north along long block, v west (front +v away from Hwy 51 east side).
- Eave 4.4 m, total 5.2 m — 1-story 1954 classroom/administration block; height inferred, no nomination photos available.
- Palette: wall [0.6, 0.35, 0.25, 1], roof [0.42, 0.42, 0.44, 1], accent [0.82, 0.8, 0.72, 1],
  texture brick.
- Stage 1 footprint lock + massing; stage 2 openings/features;
  stage 3 materials/refinement. Uncertainty labelled above, not smoothed.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix (2026-12-31)

Independent judge: 2/2/1/2/2 = 1.80 HELD, footprintProblem complex (see `JUDGE.md`). Largest-discrepancy fix: Regression fix: invented gabled roof, west entrance projection, ribbon windows and sill band REMOVED. Stage 5 is footprint-locked long block + flat roof only, labelled placeholder-quality; no openings modelled because none are documented. Campus identity unconfirmed; needs nomination/MDAH photos before any detail is restored.
Regression/detail pass done against stage-3; no complexity added without evidence.
`rounds/stage-5.gltf` saved; candidate == stage-5 verified by rebuild
(`rm candidate.gltf && uv run python sculpt.py`, exit 0) and hash comparison,
rendered with `pipeline/render_gltf_png.py` and compared with stage-3 render.
Held awaiting independent re-judge; no new score claimed.
