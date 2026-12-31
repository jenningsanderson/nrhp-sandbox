---
nrhp_ref: '97001378'
name: Weir, Col. John, House
state: mississippi
county: choctaw
city: Weir
address: 102 Ann St.
gers_id: ae5c2b4f-b288-496f-a866-412e148f4690
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.2889787
lat: 33.257929625
eave_height_m: 4.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001378.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001378.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001378
sculpt: sculpt.py
anchor:
  lon: -89.2889787
  lat: 33.257929625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000089a18b3c7f5256c009f2fd1e06a14040591a530b805256c0877b760a03a14040433d7d047e5256c094b99e8d01a1404073c4b5357d5256c0aaeffca204a1404089a18b3c7f5256c009f2fd1e06a14040
  bbox:
  - -89.2890652
  - 33.2578599
  - -89.2888922
  - 33.2579993
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8a5f2730-b4a3-4189-8933-4f020253fc22
  judge_agent: ecd13cde-00d0-4a63-8a4f-e7a083d9f32e
  fix_agent: bcf5f79b-973b-43d2-9e27-d7bb47893fe1
  rejudge_agent: b0db5e79-a49f-4dca-bd5f-1823443cb1b5
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001378 — Weir, Col. John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing),
`stage-2.gltf` (openings/features), `stage-3.gltf` (materials/refinement
candidate; no stage-4, judge gate). Stage-5 = candidate (stage-3 was the judged candidate), verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-31.
Rendered with `pipeline/render_gltf_png.py` and compared with the
nomination photos. **Sculptor only — held awaiting independent judge;
no score claimed.**

## Evidence

- 1878 1-story weatherboard side-gabled Greek Revival house, east facade 5 bays with reconstructed central gabled portico (boxed columns), paired 4-panel doors, 6/6 windows (Section 7).
- U-shaped plan with rear (west) wings and recessed porches; north/south elevations 4 bays; chimneys removed; stone/brick piers. Photos: white house, picket fence, rear U wings with gable ends.

## Match decision

- GERS `ae5c2b4f-b288-496f-a866-412e148f4690` (Overture 2026-12-16.0, version 4,
  sources ['Microsoft ML Buildings'], score 23.4, dist 16.6 m,
  area 143.3 m2, ML height 3.592461109161377).
- assumptive: nearest footprint 16.6 m (<=25 m), score 23.4, 143.3 m2, west of Ann St. matching east facade/road; ML rectangle covers U-plan bbox. Second candidate 4f6f65ae (186.7 m2, 24.2 m, north) not chosen - farther and off the Ann St. frontage; identity flagged assumptive.
- Anchor (-89.28897870, 33.25792963) = footprint ring vertex-mean;
  NRHP point [-89.28872412599998, 33.258004663000065] not used as origin.
- Flags: assumptive-nearest<=25m, identity-uncertain-flagged.

## Model

- Frame: u SSW along east facade, v ESE (front +v to Ann St.); U-plan rear wings west (-v).
- Eave 4.6 m, total 6.8 m — 1-story Greek Revival, side-gabled; photo proportion.
- Palette: wall [0.92, 0.9, 0.84, 1], roof [0.4, 0.38, 0.35, 1], accent [0.3, 0.36, 0.4, 1],
  texture clapboard.
- Stage 1 footprint lock + massing; stage 2 openings/features;
  stage 3 materials/refinement. Uncertainty labelled above, not smoothed.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix (2026-12-31)

Independent judge: 4/3/3/4/2 = 3.20 HELD, footprintProblem unsure-match (see `JUDGE.md`). Largest-discrepancy fix: Rear wings narrowed so the U recess is cut open as a recessed porch (deck, attenuated columns, shed roof, rear doors/windows); corner pilasters and entablature bands; south door added. Assumptive identity and ML-rectangle footprint remain flagged.
Regression/detail pass done against stage-3; no complexity added without evidence.
`rounds/stage-5.gltf` saved; candidate == stage-5 verified by rebuild
(`rm candidate.gltf && uv run python sculpt.py`, exit 0) and hash comparison,
rendered with `pipeline/render_gltf_png.py` and compared with stage-3 render.
Held awaiting independent re-judge; no new score claimed.
