---
nrhp_ref: 82000172
name: Ket Hing Society Building
state: hawaii
county: Maui
city: Keokea
address: Cross Rd.
gers_id: f3cc24f6-4c40-4d12-89d6-3a74306cd5da
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; assumptive match in 3-building complex, unverified
lon: -156.350158
lat: 20.7063805
eave_height_m: 6.4
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000172.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000172.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000172
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; assumptive match in 3-building complex, unverified
  sculptor_agent: 4d5cc557-f12c-45ad-8e8c-c605b456397b
  judge_agent: 299ffd6b-792f-4772-b83b-1e747b93c15e
  fix_agent: 5ab634d2-e8c3-4ab4-9570-4a9b7abbecad
  rejudge_agent: 26c99013-fc25-406e-92f9-0e94482901b2
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -156.350158
  lat: 20.7063805
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000c1feebdc348b63c08eca4dd4d2b43440809c3061348b63c0e25817b7d1b43440f19c2d20348b63c0e54526e0d7b4344032ffe89b348b63c091b75cfdd8b43440c1feebdc348b63c08eca4dd4d2b43440
  bbox:
  - -156.350203
  - 20.706325
  - -156.350113
  - 20.706436
publishable: false
---

# 82000172 - Ket Hing Society Building

Bespoke `sculpt.py` (no arguments, writes `candidate.gltf`; final = stage 3,
judge later by separate agent). Rounds `rounds/stage-1.gltf`,
`stage-2.gltf`, `stage-3.gltf` (= candidate). Rendered `render.png` via
`pipeline/render_gltf_png.py`, compared with nomination photo. No generator,
no photo textures. Index/county README are coordinator's; not touched.

## Evidence
Section 7 read; Photo p.1 front+side SW viewed. Details in sculpt.py docstring.

## Match decision
Nearest f3cc24f6 accepted assumptively, 17.5m, 10.9x6.4m clubhouse rectangle; L-shaped 1853e80f likely other complex building.

## Stages
1 clubhouse+rear shed+gable; 2 front verandahs/doors/windows/steps; 3 red panels/arch vent/cornice/bargeboard.

## Gaps / held flags
complex of 3, main only; match assumptive. Eave 6.4 m, total 8.6 m.

## Stage 5 fix round (judge HELD 2.80)
Main gable spans house only (ridge/total 8.3 m) behind a separate
lower-pitched verandah shed roof; rear shed roof replaced with a simple
low slab (no spiky broken planes); dark walls per Photo p.1 (texture x
baseColorFactor = [0.24,0.19,0.14]) with white posts/rails; solid red
gable/window removed, red only on door-flanking panels, arched vent
moved into main gable end with pale scalloped-shingle stripes; side
walls plain with one upper window. `rounds/stage-5.gltf` saved, render
re-checked. FOOTPRINTS unchanged.

## Judge reviews

# JUDGE — 82000172 Ket Hing Society Building

Independent judge (did not sculpt these models). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3 (SKILL.md judge loop). Categories: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3.0/3.0/2.5/2.5/3.0 = 2.80
Verdict: HELD
Largest discrepancy: Single large gable roof spans house and both verandah levels, whereas Photo p.1 shows a low main gable behind a separate lower-pitched verandah roof; rear shed also renders as spiky broken planes at the back.

Independent judge (did not sculpt). Evidence: Section 7 (main two-story clubhouse c.1907, single-wall, verandahs across front both floors, low main gable corrugated iron, boxed cornices, sawn bargeboards, scalloped-shingle gable ends with arched louvered vents, double five-panel doors flanked by red/gold panels, one-story rear shed; complex of three) and Photo p.1 front+side (dark side wall, one upper side window, white posts/rails, front steps). Render compared.
- Massing/roof 3.0: narrow two-story block, front verandahs and rear shed present in plan, but roof unification and shed geometry are wrong/broken in render.
- Openings/bays 3.0: central double doors, flanking windows both floors, steps; side elevation has extra lower windows vs photo's plain side with one upper window.
- Features 2.5: red/gold door panels, arch vent, cornice/bargeboard hints present; vent is on verandah gable face not clearly in scalloped gable end, panels barely legible.
- Materials/color 2.5: render walls pale tan vs dark walls in photo; solid red gable end and red window misstate scalloped shingles; corrugated roof reads flat grey.
- Footprint fit 3.0: assumptive nearest f3cc24f6, 17.5 m, 10.9x6.4 m rectangle is a plausible clubhouse envelope and rejecting L-shaped 1853e80f as another complex building is reasoned, but in a 3-building complex identity is not verified; other structures unmodelled.
Regression/detail: stage-3 solid-red gable/vent treatment is a detail regression; bay regularity retained.

## Re-judge (independent, stage-5 fix)
Re-judge scores: 3.5/3.5/3.0/3.5/3.0 = 3.30
Verdict: HELD
Largest discrepancy: Stage-5 fixes verified in render/sculpt — low main gable behind separate lower verandah roof, clean low rear-shed slab (no spiky planes), dark walls with white posts/rails and plain side with one upper window matching Photo p.1, red only on door panels, arched vent in main gable end — but front verandah/doors/panels are barely legible from render angle, scalloped-shingle gable treatment is only pale stripes, and match remains assumptive in a 3-building complex (other structures unmodelled).
Regression check: No regression — solid red gable/window removed, extra side windows removed, regular front bays retained. Footprint unchanged 3.0 (17.5 m, assumptive). Mean <3.5, hence HELD despite no category <3.
