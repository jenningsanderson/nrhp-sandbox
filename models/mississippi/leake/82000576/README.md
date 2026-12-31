---
nrhp_ref: '82000576'
name: Jordan House
state: mississippi
county: leake
city: Carthage
address: E. Franklin St.
gers_id: ca0e0c51-f135-4a14-9eef-16f5c3206f1a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.53059551
lat: 32.73819294
eave_height_m: 7.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000576.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000576.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000576
sculpt: sculpt.py
anchor:
  lon: -89.53059551
  lat: 32.73819294
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000005e58480af66156c0020f0c207c5e4040f992d794f56156c0674a46297c5e4040b8ba5285f56156c039b874cc795e4040dd578a89f26156c0c29b7f057a5e40404ecbb4a2f26156c0a2009bbd7d5e4040ca709758f46156c08a90ba9d7d5e4040f4064e6cf46156c08f5b2789805e4040ec5113d8f76156c035fcb847805e4040f85bf1c3f76156c061b5e8537d5e4040f9331713f66156c00de59f747d5e40405e58480af66156c0020f0c207c5e4040
  bbox:
  - -89.5307522
  - 32.738092
  - -89.5304283
  - 32.7382976
publishable: false
footprint_problem: too-big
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

# 82000576 — Jordan House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing),
`stage-2.gltf` (openings/features), `stage-3.gltf` (materials/refinement
candidate; no stage-4, judge gate). Stage-5 = candidate (stage-3 was the judged candidate), verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-31.
Rendered with `pipeline/render_gltf_png.py` and compared with the
nomination photos. **Sculptor only — held awaiting independent judge;
no score claimed.**

## Evidence

- 1873/1908 2-story Colonial Revival frame house on brick piers, hipped roof, 2 interior brick chimneys, six-bay facade with 1-story gallery wrapping west side, turned columns/balusters (Section 7).
- Gabled-roof projections (2 on facade, 1 west) with square leaded-glass attic windows; 1/1 windows; center entrance with transom/sidelights; carriage house NE.
- Direction conflict labelled: text says "northerly facade", photo caption says southerly facade looking northerly; street logic (NE corner of Jordan and E. Franklin, front south) followed.

## Match decision

- GERS `ca0e0c51-f135-4a14-9eef-16f5c3206f1a` (Overture 2026-12-16.0, version 4,
  sources ['Microsoft ML Buildings'], score 19.7, dist 20.3 m,
  area 422.2 m2, ML height 5.65455961227417).
- assumptive: nearest footprint 20.3 m (<=25 m), score 19.7, area 422.2 m2, north of E. Franklin matching road/corner. Second candidate 01bb0fdb (554.0 m2) south across E. Franklin explicitly rejected. Footprint 30.3x22.7 m bbox may merge gallery/carriage house - footprint problem flagged.
- Anchor (-89.53059551, 32.73819294) = footprint ring vertex-mean;
  NRHP point [-89.53059299899996, 32.737910707000026] not used as origin.
- Flags: assumptive-nearest<=25m, wrong-nearest-rejected, merged-footprint-flagged, direction-conflict-flagged.

## Model

- Frame: u west along south facade, v south (front +v to E. Franklin); footprint merges gallery/rear/carriage elements, flagged.
- Eave 7.4 m, total 10.6 m — 2-story Colonial Revival frame, hipped roof; footprint ML h 5.65 partial, photo proportion.
- Palette: wall [0.92, 0.9, 0.84, 1], roof [0.35, 0.33, 0.3, 1], accent [0.3, 0.36, 0.4, 1],
  texture clapboard.
- Stage 1 footprint lock + massing; stage 2 openings/features;
  stage 3 materials/refinement. Uncertainty labelled above, not smoothed.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix (2026-12-31)

Independent judge: 2/3/2/3/2 = 2.40 HELD, footprintProblem merged (see `JUDGE.md`). Largest-discrepancy fix: Facade compressed 29 m to 19 m within the merged footprint; gallery wraps west side with turned columns, paired brackets and baluster rails; west gabled bay with attic window and side-gallery door; attic windows on projection faces; rear elevation fenestrated. No shutters: Section 7 says windows were never closed by shutter blinds. Assumptive identity/merged footprint remain flagged.
Regression/detail pass done against stage-3; no complexity added without evidence.
`rounds/stage-5.gltf` saved; candidate == stage-5 verified by rebuild
(`rm candidate.gltf && uv run python sculpt.py`, exit 0) and hash comparison,
rendered with `pipeline/render_gltf_png.py` and compared with stage-3 render.
Held awaiting independent re-judge; no new score claimed.
