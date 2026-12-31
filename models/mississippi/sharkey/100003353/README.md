---
nrhp_ref: '100003353'
name: Georgianna
state: mississippi
county: sharkey
city: Cary vicinity
address: SW of Powell and Cary-Blanton Roads
gers_id: e82737ca-4559-489e-aaa6-5ba2ac95a57a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.952935725
lat: 32.791487975
eave_height_m: 7.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003353.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003353.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003353
sculpt: sculpt.py
anchor:
  lon: -90.952935725
  lat: 32.791487975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000049038937fcbc56c0fa83dca05165404072ef2b20febc56c066b098c750654040efb4eb94fdbc56c09de96f534d654040fc68ddabfbbc56c0c67c8a2d4e65404049038937fcbc56c0fa83dca051654040
  bbox:
  - -90.9530106
  - 32.7914223
  - -90.9528608
  - 32.7915536
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8a5f2730-b4a3-4189-8933-4f020253fc22
  judge_agent: ecd13cde-00d0-4a63-8a4f-e7a083d9f32e
  fix_agent: bcf5f79b-973b-43d2-9e27-d7bb47893fe1
  rejudge_agent: b0db5e79-a49f-4dca-bd5f-1823443cb1b5
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100003353 — Georgianna

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing),
`stage-2.gltf` (openings/features), `stage-3.gltf` (materials/refinement
candidate; no stage-4, judge gate). Stage-5 = candidate (stage-3 was the judged candidate), verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-31.
Rendered with `pipeline/render_gltf_png.py` and compared with the
nomination photos. **Sculptor only — held awaiting independent judge;
no score claimed.**

## Evidence

- c.1850 2.5-story raised planter cottage, south-facing: brick first-floor pens about 20 ft wide x 34 ft deep each side of open center passage, sawn heavy-timber second floor with horizontal battens, transverse gable roof now corrugated tin (Section 7).
- Full-width undercut 2-story south gallery extending about 12 ft beyond south wall; 2-story north gabled porch over passage only; collapsed interior chimneys; originally whitewashed, windows removed at nomination.
- 3-bay front; east/west sides 3 window bays per floor plus 2 gable windows. Photos confirm weathered gray-brown timber over brick ground floor, gallery posts. Restored since nomination.

## Match decision

- GERS `e82737ca-4559-489e-aaa6-5ba2ac95a57a` (Overture 2026-12-16.0, version 4,
  sources ['Microsoft ML Buildings'], score 30.0, dist 45.7 m,
  area 136.5 m2, ML height 3.4083945751190186).
- campus/tract polygon overlap (score 30); only 2 footprints within 220 m. Chosen southern, larger footprint (136.5 m2, h 3.41) as the house; northern 103.3 m2 footprint judged a former slave dwelling (two stood on site per Delta Magazine). ML footprint is smaller than documented plan (pens+passage about 15 m wide) - partial capture flagged.
- Anchor (-90.95293573, 32.79148798) = footprint ring vertex-mean;
  NRHP point [-90.95251901541425, 32.79181820058534] not used as origin.
- Flags: polygon-overlap-identity-uncertain, footprint-undersize-flagged, other-footprint-flagged.

## Model

- Frame: u WSW across south front, v SSE (front +v, gallery beyond v1); footprint smaller than documented plan, flagged.
- Eave 7.2 m, total 9.6 m — 2.5-story raised cottage; brick first floor, timber second floor, transverse gable; photo proportion.
- Palette: wall [0.45, 0.36, 0.28, 1], roof [0.55, 0.52, 0.48, 1], accent [0.3, 0.26, 0.22, 1],
  texture clapboard.
- Stage 1 footprint lock + massing; stage 2 openings/features;
  stage 3 materials/refinement. Uncertainty labelled above, not smoothed.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix (2026-12-31)

Independent judge: 3/2/2/2/2 = 2.20 HELD, footprintProblem too-small (see `JUDGE.md`). Largest-discrepancy fix: Plan enlarged to documented pens+passage (~14.6 m wide): brick pens (accent) flanking open centre passage with cistern, whitewash timber upper floor with horizontal battens, tin roof; north porch ground floor opened (posts only); passage doors moved to second floor with sidelights/transoms both ends; gallery roof integrated as main-slope continuation, rail on deck edge. Footprint still undersize/identity unproven, flagged.
Regression/detail pass done against stage-3; no complexity added without evidence.
`rounds/stage-5.gltf` saved; candidate == stage-5 verified by rebuild
(`rm candidate.gltf && uv run python sculpt.py`, exit 0) and hash comparison,
rendered with `pipeline/render_gltf_png.py` and compared with stage-3 render.
Held awaiting independent re-judge; no new score claimed.
