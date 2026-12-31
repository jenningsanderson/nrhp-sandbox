---
nrhp_ref: 07000648
name: McGehee Plantation
state: mississippi
county: tate
city: Senatobia
address: 950 Ed Nelson Dr.
gers_id: f1165cb1-7d1a-4198-b52d-d71982c56902
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.9543054
lat: 34.5599497
eave_height_m: 7.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000648.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000648.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000648
sculpt: sculpt.py
anchor:
  lon: -89.9543054
  lat: 34.5599497
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000142d2faf127d56c053a3a190ae4741402bc24d46157d56c0a773ea6fae47414084ae8e2d157d56c009d68228a947414086bafe13127d56c0c742194fa9474140af50b527127d56c0bfa14b93ad47414097af26aa127d56c0ad646c8dad474140142d2faf127d56c053a3a190ae474140
  bbox:
  - -89.9544235
  - 34.5598498
  - -89.9542284
  - 34.5600148
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 60ea0aee-f6e9-49e4-a44f-a7582ef0252f
  judge_agent: 971fcd15-1400-4d33-8ab3-f410b13b5b2a
  fix_agent: 1a78643c-29fe-4844-896e-a7d66cc4d6eb
  rejudge_agent: 31b52b17-f9a3-48c0-95a6-f7add1207046
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000648 — McGehee Plantation

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (= candidate, materials/refinement);
`rounds/render.png` rendered for sculptor check.
Status held: stage-5 fix done, awaiting independent re-judge; reassigned footprint, front compass conflict in sources. Judge scores/verdict in JUDGE.md (HELD).

## Evidence

c.1855 Greek Revival 2-story weatherboard box, low hipped metal roof, full entablature with dentil frieze, corner pilasters, 5-bay center-hall plan, 3-bay 2-story tetrastyle portico with triangular pediment, square columns on brick pedestals, double-leaf door with cobalt sidelights/transom, cast-iron balcony above, 6/6 windows with dark green shutters, side windows ~10 ft tall 2 bays each side, 2 internal stuccoed chimneys, 14-ft ceilings, rear 1-story enclosed shed porch. Text+Photos PDF read/viewed; sources conflict on front compass (text west approach vs photo caption east facade).

## Match decision

NRHP point is parcel/road point 82 m east; f1165cb1 (300 m2, 17.9x18.2 m, h6.40) is nearest house-size footprint, east protrusion read as portico; next candidates 51-56 m2 outbuildings rejected. Reassigned, anchor unverified. Chosen GERS `f1165cb1-7d1a-4198-b52d-d71982c56902` v4 (Overture 2026-12-16.0,
sources ['Microsoft ML Buildings'], footprint area 300 m2). Anchor is the
footprint ring vertex-mean (-89.9543054, 34.5599497),
verified: false.

## Model

Frame u 15 m at -90 deg, v depth 14.5 m, principal facade
at +v. Eave 7.6 m, total 9.6 m from nomination description
and photo proportion (Overture ML height not used). Palette wall [0.95, 0.94, 0.9, 1],
roof [0.55, 0.57, 0.58, 1], accent [0.16, 0.28, 0.2, 1], texture weatherboard.
Lettering/signage not modeled. Gaps and inference are flagged in the held
reason and match decision above; uncertainty is labeled, not smoothed.

## Stage 5 fix round

Independent judge (stage-4 gate) scored this HELD; largest discrepancy and fixes are in `JUDGE.md`. Stage 5 addresses it: pediment separated from hip roof (entablature below eave, distinct triangular gable), square columns on brick pedestals, shutters + dentils + pilasters, railed balcony on brackets (no floating slab), rear shed porch walled with door/windows, facade windows on main wall. Front-compass conflict and reassigned footprint remain flagged. Regression/detail pass: window/bay rhythm kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. `candidate.gltf` == `rounds/stage-5.gltf` (hash-verified); `rounds/render.png` re-rendered. Still HELD awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — 07000648 McGehee Plantation (Tate County, Mississippi)

Judge: independent of sculptor (sculptor_agent 60ea0aee-f6e9-49e4-a44f-a7582ef0252f); did not sculpt.
Method: Sec.7/nomination text + NPS photos in nps-cache/tranche5-work (photos not digitized where noted), candidate.gltf rendered at azimuths 45/135/225/315 and compared; stage-1/2/3 regression + detail pass. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/2.5/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Portico pediment merges into the main hipped roof instead of a distinct triangular pediment on a tetrastyle colonnade; cast-iron balcony is a floating green slab and rear shed porch a detached roof slab. Reassigned footprint + front-compass conflict unresolved.
footprintProblem: reassigned

## Fixes required
1. Separate pediment/entablature from hip roof; square columns on brick pedestals at correct spacing.
2. Replace balcony slab with railed balcony; wall the rear shed porch; verify front orientation/footprint identity before passing.

## Regression / detail pass
Shuttered windows regular; dentil entablature/pilasters not legible. Stage tris 36/404/890, candidate=stage-3; no complexity-without-evidence regression beyond balcony slab.

## Independent re-judge — stage 5

Re-judge: independent, did not sculpt/judge/fix this model. Method: SKILL-main.md rubric (massing/roof, openings/bays, features, materials/color, footprint fit); README evidence + Sec.7/nomination text and NPS photos in nps-cache (not-digitized/text-embedded noted in README), stage-5 candidate rendered at azimuths 45/135/225/315 vs stage-3 az45 for regression/detail pass; painter-sort diagonal/X artefacts and untextured render walls not penalised, materials judged from palette/texture. candidate.gltf == rounds/stage-5.gltf (hash-verified in judge sheets). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/4/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Reassigned footprint and unresolved front-compass conflict (text west approach vs photo caption east facade) cap fit; pediment is separated and balcony railed, but pediment/entablature still reads shallow against the hip roof.
footprintProblem: reassigned

Regression / detail pass: No regression: shuttered 6/6 rhythm regular, square columns on brick pedestals, rear shed porch walled; dentils/pilasters present but faint.
