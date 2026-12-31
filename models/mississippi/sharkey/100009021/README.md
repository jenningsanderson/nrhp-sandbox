---
nrhp_ref: '100009021'
name: Tucker House
state: mississippi
county: sharkey
city: Cary
address: 12862 US 61
gers_id: a903615b-0b48-450d-b517-6c4d7afda47e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.924940075
lat: 32.81075065
eave_height_m: 7.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009021.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009021.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009021
sculpt: sculpt.py
anchor:
  lon: -90.924940075
  lat: 32.81075065
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e67ee25b33bb56c04c14c6bbc86740400fd07d3933bb56c0ef79596ec467404076429e1331bb56c0a7e1009fc467404016516e3631bb56c0047c6decc8674040e67ee25b33bb56c04c14c6bbc8674040
  bbox:
  - -90.9250097
  - 32.8106821
  - -90.9248704
  - 32.8108192
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8a5f2730-b4a3-4189-8933-4f020253fc22
  judge_agent: ecd13cde-00d0-4a63-8a4f-e7a083d9f32e
  fix_agent: bcf5f79b-973b-43d2-9e27-d7bb47893fe1
  rejudge_agent: b0db5e79-a49f-4dca-bd5f-1823443cb1b5
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009021 — Tucker House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing),
`stage-2.gltf` (openings/features), `stage-3.gltf` (materials/refinement
candidate; no stage-4, judge gate). Stage-5 = candidate (stage-3 was the judged candidate), verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-31.
Rendered with `pipeline/render_gltf_png.py` and compared with the
nomination photos. **Sculptor only — held awaiting independent judge;
no score claimed.**

## Evidence

- NPS nomination not digitized (placeholder PDFs, listed Mar 2024; also Weissinger/Williams House); description from MDAH property 17449 brief, labelled honestly.
- 2.5-story wood-frame Tudor Revival, stucco and brick veneer, half-timbering second story, hipped clay-tile roof with numerous gable projections, two 2.5-story front-gable projections at each corner of east-facing main facade (MDAH).
- Partial-width flat-roof porch with balustrade between projections, paired box columns on brick piers; first floor 3-bay W-D-WWW, second floor WW-WWW-WW diamond-light/1 windows, third floor 9/1 windows and central gabled dormer with half-timbering.

## Match decision

- GERS `a903615b-0b48-450d-b517-6c4d7afda47e` (Overture 2026-12-16.0, version 4,
  sources ['Microsoft ML Buildings'], score None, dist None m,
  area None m2, ML height 7.137791633605957).
- NRHP point about 165 m south of house; nearest footprint to that point (42ef99fe, 14.5 m, h 4.46) explicitly rejected as wrong building. Address geocode (12862 US 61) and Wikipedia coordinates fall on chosen footprint a903615b (14x16 m bbox, ML h 7.14, fits 2.5 stories), east facade to highway. Reassignment flagged.
- Anchor (-90.92494007, 32.81075065) = footprint ring vertex-mean;
  NRHP point [-90.92550299999994, 32.80933300000004] not used as origin.
- Flags: nps-not-digitized-mdah-brief, nrhp-point-wrong-reassigned, wrong-nearest-rejected.

## Model

- Frame: u south along east facade, v east (front +v to US 61).
- Eave 7.8 m, total 10.4 m — 2.5-story Tudor Revival; footprint ML height 7.14 m supports eave; photo/MDAH proportion.
- Palette: wall [0.78, 0.68, 0.55, 1], roof [0.55, 0.3, 0.2, 1], accent [0.3, 0.25, 0.2, 1],
  texture stucco.
- Stage 1 footprint lock + massing; stage 2 openings/features;
  stage 3 materials/refinement. Uncertainty labelled above, not smoothed.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix (2026-12-31)

Independent judge: 3/2/3/3/3 = 2.80 HELD, footprintProblem unsure-match (see `JUDGE.md`). Largest-discrepancy fix: Windows moved onto the front-gable projection faces (all floors incl. gable), diamond-light discs; half-timber rails/studs and brick-veneer first story differentiated; dark glass. No digitized nomination obtained (cached MDAH file is a 404 per judge), reassignment remains flagged.
Regression/detail pass done against stage-3; no complexity added without evidence.
`rounds/stage-5.gltf` saved; candidate == stage-5 verified by rebuild
(`rm candidate.gltf && uv run python sculpt.py`, exit 0) and hash comparison,
rendered with `pipeline/render_gltf_png.py` and compared with stage-3 render.
Held awaiting independent re-judge; no new score claimed.
