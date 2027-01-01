---
nrhp_ref: '85000788'
name: Carr, George, Ranch House
state: oklahoma
county: ellis
city: Camargo
address: NW of Camargo
gers_id: f12249b5-851a-437e-9e25-48242cb7f100
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -99.385337
lat: 36.04204266666667
eave_height_m: 5.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000788.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000788.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000788
sculpt: sculpt.py
anchor:
  lon: -99.385337
  lat: 36.04204266666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e014562aa8d858c06ea5d76663054240af5c6f9ba9d858c06ea5d76663054240af5c6f9ba9d858c08735954561054240af42ca4faad858c08735954561054240af42ca4faad858c01cb3ec4960054240e014562aa8d858c01cb3ec4960054240e014562aa8d858c06ea5d76663054240
  bbox:
  - -99.385395
  - 36.042001
  - -99.385264
  - 36.042096
publishable: false
footprint_problem: too-small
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000788 — Carr, George, Ranch House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge-fix round).
Status held: judge HELD (see JUDGE.md); stage-5 fix candidate awaiting independent re-judge.

## Evidence (Section 7 read; photos viewed)

Large two-story wooden-log ranch house c.1894, approx 48x37ft, frame hall added south side early-1900s. Photo viewed: main steep shingled gable block, lower gabled wing with massive external stone chimney, smaller brick chimney on main ridge, sparse small windows, weathered log/wood walls.

## Match decision

Chosen GERS `f12249b5-851a-437e-9e25-48242cb7f100` v4, score 30.0, dist 10.0 m,
area 96.0 m², sources Microsoft ML Buildings. Assumptive nearest 10.0m score30.0 area96.0 L-shaped 11.8x10.5m, next candidate 64.5m; footprint smaller than nomination 48x37ft (165m2) so identity_held / footprint too-small flagged. Rural address, no road match available.
Anchor = footprint ring vertex-mean (-99.385337, 36.04204266666667), never the NRHP point (-99.38531112499999, 36.04191078800005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.8×10.5 m block on footprint axes (u at 0°), roof/portico/wing massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, awnings/signage forms as documented; lettering/emblems not modelled.

Heights eave 5.6 m / total 8.2 m from nomination form and photo proportion.
Palette WALL [0.36, 0.25, 0.17, 1], ROOF [0.42, 0.36, 0.3, 1], ACCENT [0.15, 0.16, 0.18, 1], texture clapboard.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient for form; identity caveats above remain.

Stage 5 fix (judge HELD 2.7, footprint too-small): massive stone chimney rebuilt attached to wing west wall, tapered dark-stone stack with cap (was detached pale tower); log courses added to main block and south hall, wall palette darkened to weathered log; roof overhangs reduced. Assumptive footprint 96m2 vs nomination ~48x37ft (165m2) remains identity-held/too-small - not fixable by sculpting, needs identity verification. Awaiting independent re-judge.
Regression check vs stage-3: no added complexity without nomination/photo evidence; massing, footprint, anchor, heights unchanged.

## Judge reviews

# Judge — 85000788 Carr, George, Ranch House (independent, separate from sculptor)
Evidence: nomination Section 7 + photo in cache-ok1-3; candidate render viewed.
Scores: 3/3/3/2.5/2 = 2.7
Verdict: HELD
Largest discrepancy: assumptive footprint 96m2/L-shaped 11.8x10.5m is far under nomination approx. 48x37ft (165m2), so identity/scale are unproven; massive stone chimney renders as a detached pale tower.
footprintProblem: too-small
Critique: Steep shingled main gable, lower gabled south hall/wing, external stone chimney plus smaller ridge chimney, and sparse small windows capture the photo silhouette. Log construction is not legible (clapboard texture, smooth walls), wing/main junction and chimney attachment/material are weak, openings are inferred. Regression/detail: windows sparse and regular, no spurious ornament/dormers; chimney proportion/colour and roof overhangs need correction after footprint/identity verification. Rural assumptive match (10m, score 30, no road match) remains held.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: assumptive 96 m2 L footprint far under nomination ~48x37 ft (165 m2); identity/scale unproven and stone chimney still a tall dark tower
footprintProblem: too-small
Re-judge (separate): stage-5 render vs cached NPS photo/Section 7 (cache-ok1-3). Chimney now attached/tapered, log courses and darker weathered palette legible. Regression vs stage-3: log striping heavy/over-regular, windows sparse-regular, no spurious ornament/dormers.
