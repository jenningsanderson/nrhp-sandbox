---
nrhp_ref: 82001683
name: Meetinghouse, The
state: new-hampshire
county: hillsborough
city: Hollis
address: Monument Sq.
gers_id: 01738ab9-9c66-40bd-8708-8d842e752bf9
overture_version: 4
status: finished
lon: -71.587795975
lat: 42.739765975
eave_height_m: 5.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001683.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001683.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001683
sculpt: sculpt.py
anchor:
  lon: -71.587795975
  lat: 42.739765975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000486b0c3aa1e551c0b7007ed7b15e4540c059efdca0e551c05ac235d2ad5e4540f14520039ee551c030fbd060ae5e454068d542249ee551c0ed050bccaf5e4540223251299be551c06a3b5c61b05e45404bf619619be551c05107c3cab25e454014758b659fe551c0c96b6f01b25e4540fc32bd699fe551c081d31632b25e4540486b0c3aa1e551c0b7007ed7b15e4540
  bbox:
  - -71.5879655
  - 42.7396796
  - -71.5875953
  - 42.7398313
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001683 — Meetinghouse, The

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-4 judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

L-shaped 2.5-story saltbox, clapboard, symmetrical center entry south lane facade, 6/6 sash, two chimneys at rear wall of front rooms, rear roof slopes to 1 story, early west/Square ell with bow shop windows and porch, small east additions. Photo: southern facade, long 2-story block, center-left entry hood, bow window.

## Match decision

Chosen GERS `01738ab9-9c66-40bd-8708-8d842e752bf9` v4, score 34.0, dist 6.0 m,
area 311 m², sources Microsoft ML Buildings. score 34.0, dist 6.0m, 311m2 L-plan matches text; 596m2 candidate at 11.8m is named Hollis Town Hall, rejected.
Identity: confident (score>=34, Town Hall rejected).
Anchor = footprint ring vertex-mean (-71.587795975, 42.739765975), never the NRHP point
(-71.58770865799994, 42.73966565300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 8°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps as documented; lettering not modelled.

5. Stage-5 fix (judge 3.40, largest: east ell over-prominent, rear dormer fin): east ell lowered (eave 4.2/ridge 6.1), shortened/narrowed with separate 1-story east addition, windows re-rhythmed; rear dormer removed so saltbox rear slope reads cleanly.

Heights eave 5.4 m / total 8.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82001683 Meetinghouse, The
Judge agent: separate judge
Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Reduce east ell height/length emphasis and fix rear dormer fin so saltbox rear slope reads cleanly.
footprintProblem: none
L-plan saltbox with rear shed slope and ell matches text, though ell is over-prominent vs small additions in photo.
Symmetrical 6/6-style sash and center door regular; bow shop window approximated as projection.
Entry hood, steps, band and two rear chimneys present; dormer creates silhouette fin in render.
White clapboard correct. Score34/dist6m L footprint, Town Hall candidate rightly rejected.
Regression/detail: window regularity and silhouette details checked against NPS text/photos in render + sculpt.py; no signage modelled.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.6
Verdict: PASS
Largest discrepancy: East ell still long relative to the main block; shorten further only if photo evidence supports it.
footprintProblem: none
Improvement vs prior 3.40: east ell lowered/shortened with a separate 1-story addition and re-rhythmed sash, rear dormer fin removed so the saltbox rear slope reads cleanly.
Regression check vs stage 3: no new complexity without evidence, window regularity and center-entry symmetry preserved, chimneys/hood/bow approximation unchanged.
Minor: the small east addition's shed roof reads slightly hip-like in render, but it is subordinate and documented.
