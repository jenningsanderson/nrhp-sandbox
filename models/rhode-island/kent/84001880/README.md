---
nrhp_ref: '84001880'
name: Valley Queen Mill
state: rhode-island
county: Kent
city: West Warwick
address: 700 Providence St.
gers_id: 222b7041-f485-4152-a89a-d1791f5c9c44
overture_version: 1
status: finished
lon: -71.51191391
lat: 41.71459639
eave_height_m: 17.5
total_height_m: 24.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001880.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001880.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001880
sculpt: sculpt.py
anchor:
  lon: -71.51191391
  lat: 41.71459639
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000120000006b92697ec6e051c016d79d9383db44406fa2f19fc9e051c023d3461a81db4440abeeec86c8e051c025dfb6007edb4440178ed607c8e051c0e9ac60657edb444035519500c6e051c0ce07baac78db4440ed28ce51c7e051c0ec0cf8a177db4440b29defa7c6e051c05ffc23c275db4440b91b446bc5e051c034bff5bc76db44405004ccd7c0e051c08830d9d369db4440710ae187b9e051c0858ec29a6fdb4440b8f8252cbbe051c09bbee83c74db4440bd6a0a09bde051c0257a19c572db4440396975cdbfe051c0c691bd9470db4440f6285c8fc2e051c093ef085d78db44406d5ff6a1c1e051c0ce91f01879db4440a2fcee67c2e051c06e3bc8467bdb44405b4af14cc3e051c0d99596917adb44406b92697ec6e051c016d79d9383db4440
  bbox:
  - -71.5123062
  - 41.7141671
  - -71.5113239
  - 41.7149529
publishable: true
held_reason: null
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: ce5584a3-10fa-4059-a2ae-4a1535f0b721
  judge_agent: 4b26c7ad-2bae-4227-8160-356a2f4b1fab
  fix_agent: effee8a4-2df9-4189-899c-ff8f512ba226
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: one-of-several
---

# 84001880 — Valley Queen Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Render attempted with `pipeline/render_gltf_png.py` twice, timed out at 100-110s (7,720 tris, shared CPU); compared geometry/bay counts against text instead. Photos PDF is caption pages only. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Valley Queen Mill: long primarily five-story L-shaped granite ashlar, almost flat gable roof, west front dominated by very tall stone stair tower steep slate hipped roof/belfry louvers/copper cresting/finial/triangular dormer, south ell east along Providence St (3-story flat roof), rambling 1-story rear additions, east square toilet/elevator tower, 9/9 sash regularly spaced, stone belt course at roof, bracketed cornice. Early mill 22 bays + 9-bay south extension =31 bays. Photos PDF contains caption pages only (no photo images) - text-only for form.

## Match decision

Chosen 222b7041 score38.9 dist1.1m area1958.5, L-plan 90m main + 27m south ell converges with 31-bay text. Rejected 453d5de8 (783.8m2 overlapping part), 2963616d (1238.3m2 E part), 4c4ed4a0 (200.9m2). Identity: confident, merged complex incl. rear additions/office excluded.
Chosen GERS 222b7041-f485-4152-a89a-d1791f5c9c44 (Overture version 1, score 38.9,
dist 1.1m, area 1958.5m2). Anchor = footprint ring vertex-mean
(-71.51191391, 41.71459639), never the NRHP point (-71.51175571699997, 41.71446377700005).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 17.5m (5 stories) tower top 24.5m from text proportions; no Overture height.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text.

5. Stage-5 fix (judge HELD 3.10, text-only): main west wall stepped to footprint (u-11.7 south of tower, u-11.3 north of it, u-14.2 only v30.9..42.7) with west bays moved onto that wall and east bays omitted where ell/toilet tower attach; invented east rear addition (u3.6..12.0, v12..30) removed — toilet tower only east of main block; north/south end walls, south-ell east end and toilet tower fenestrated per floor, tower side window pairs per floor; walls grey granite ashlar, accent stone grey, glass dark. Regression check: 31-bay regular rhythm, tower/hip roof/dormer/finial, south ell and belt course unchanged; no irregular complexity added. Candidate = rounds/stage-5.gltf, rebuilt exit 0 (8,472 tris; render attempted, painter renderer very slow on shared CPU); awaiting re-judge.

## Judge reviews

# Judge review — 84001880 Valley Queen Mill

Independent critical judge (did not sculpt). Text-only for form: Photos PDF in
cache-kent-6 contains caption pages only (ph-01..03, no photo images), so
scored against nomination Section 7 text, README, `sculpt.py`, and
`judge-render.png` rendered from `candidate.gltf` (= `rounds/stage-3.gltf`,
md5 identical) with `pipeline/render_gltf_png.py` (7,720 tris; slow render
retried to completion). Pass bar: mean >= 3.5, no category < 3, footprint
fit >= 3. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit.

Final scores: 3/3.5/3.5/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: The main block is a full-width rectangle overfilling the footprint's west strip for most of its length, and a rear addition is modelled east of the main block where the footprint has no building
footprintProblem: partial

## Per-category justification

- Massing/roof 3/5: Long five-story main block (u -14.2..3.7, v -47.5..42.7,
  eave 17.5 m, almost-flat gable ridge 19.3 m), three-story south ell
  (u 3.6..30.2, v -47.7..-29.9), tall west stair tower (to 21.0 m, steep hip
  roof to 24.5 m), east toilet/elevator tower and rear additions follow the
  documented L-shaped mill. Deductions: main block width is uniform where the
  footprint steps in; rear addition (u 3.6..12.0, v 12.0..30.0, 5.0 m) is a
  large flat-roofed block outside the footprint; end walls read as blank
  slabs in the render.
- Openings/bays 3.5/5: Regular 31-bay rhythm (2.9 m spacing, skipping the
  tower) on both long sides over five floors, and nine bays over three floors
  on the south ell, match the documented regularly spaced 9/9 sash. Tower
  front has door/window pairs per floor plus arched belfry louver.
  Deductions: main north/south end walls, ell end, toilet tower and rear
  additions are blank; tower side windows are only two at one level, not
  pairs per floor as documented.
- Features 3.5/5: Stair tower with steep hipped roof, triangular dormer,
  finial cone, belfry louver, stone belt course, bracketed cornice and
  foundation band are present. Deductions: copper cresting is only the finial
  cone; cast-iron pedestrian bridge to the office and the freestanding office
  are absent (office correctly outside the matched footprint, bridge not
  modelled); no wheelhouse/boiler-house distinction in the rear additions.
- Materials/color 3/5: Ashlar texture and dark slate/asphalt roofs are
  correct in principle. Deduction: wall colour (0.52,0.48,0.44) renders pale
  tan in `judge-render.png`, not grey granite ashlar; accent is near-black.
- Footprint fit 2.5/5: Footprint (u -18.9..30.2, v -47.7..42.7, u at 28 deg)
  west face steps from u -14.2 (v 30.9..42.7) to u -11.3/-11.7 for most of the
  length, but the model main block holds u -14.2 throughout, overfilling a
  ~2.5 m west strip; east of the main block the footprint reaches only the
  toilet tower (u to 8.9, v -0.1..8.2), while the model rear addition extends
  to u 12.0, v 12.0..30.0 outside it. South ell and tower otherwise follow
  the footprint. Identity is confident (score 38.9, 1.1 m, L-plan converges
  with 31-bay text).

## Identity assessment

Confident merged-complex match; rejected overlapping-part candidates
documented. The defect is decomposition of the merged footprint (uniform main
width, invented rear addition), not wrong identity. Text-only label must be
kept through counts/viewer: no nomination photo images exist in the cache.

## Regression/detail check

Stage 1 massing -> stage 2 regular bay windows/tower/dormer/finial -> stage 3
belt course/brackets/bands: no regression; the 31-bay window rhythm stays
regular with no irregular overlapping complexity — the strongest part of the
model. Silhouette: tower hip roof, dormer and finial present, no spire/statue
confusion.

## Concrete fix instructions (fix round)

1. Step the main block west wall in to the footprint (u about -11.7 south of
   the tower, -11.3 north of it, -14.2 only at the north section) and move
   the west bay windows onto that wall.
2. Remove or shrink the east rear addition to the footprint (toilet tower
   only east of the main block), modelling documented rear additions only
   where the footprint supports them.
3. Fenestrate end walls, ell end and toilet tower; add tower side window
   pairs per floor; recolour walls to grey granite ashlar.


## Re-judge — stage-5 (independent, did not sculpt)

Scored against prior JUDGE/README/`sculpt.py`, cache-kent-6 nomination
text/photos (84001880 text-only), `judge-render.png` (stage-3) and
`render.png` (stage-5; candidate.gltf md5 = rounds/stage-5.gltf).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Category
order: massing/roof, openings/bays, features, materials/color, footprint fit.

Re-judge scores: 3.5/4/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: Text-only (no nomination photo images): rear additions remain undifferentiated and the cast-iron bridge/office are absent; long east wall reads blank in the painter render despite coded bays
footprintProblem: partial

Massing/roof 3.5: west wall stepped to footprint, invented east rear addition removed, toilet tower only east of main block. Openings 4: regular 31-bay rhythm retained, end/ell/toilet walls and tower side pairs fenestrated. Features 3.5: stair tower, hip roof, dormer, finial, belt course; cresting/bridge absent. Materials 3.5: grey granite ashlar, stone accent, dark glass/roof. Footprint 3.5: stepped main width and removal fix prior overfill; merged-complex decomposition still approximate. Regression: no regression; bay regularity and tower silhouette retained. Stage-5 render.png rendered by re-judge from candidate.gltf (=rounds/stage-5.gltf).
