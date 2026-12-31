---
nrhp_ref: 79000202
name: Merrimack County Courthouse
state: new-hampshire
county: merrimack
city: Concord
address: 163 N. Main St.
gers_id: 45d49942-ad87-43c5-bf2c-f201e069da91
overture_version: 2
status: held
lon: -71.5386069
lat: 43.2099206
eave_height_m: 9.5
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000202.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000202.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000202
sculpt: sculpt.py
anchor:
  lon: -71.5386069
  lat: 43.2099206
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000d09d60ff75e251c06dca15dee59a45406ef9484a7ae251c05019ff3ee39a454045662e7079e251c04016a243e09a4540215c01857ae251c028ee7893df9a45402cf015dd7ae251c046d3d9c9e09a45402cd670917be251c0b189cc5ce09a454015e2917879e251c0d2a6ea1ed99a4540bdfe243e77e251c001f73c7fda9a4540b16a10e676e251c08509a359d99a454078d4981073e251c01edc9db5db9a4540d09d60ff75e251c06dca15dee59a4540
  bbox:
  - -71.538792
  - 43.209751
  - -71.538273
  - 43.21014
publishable: false
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b33a99b8-1099-4ff3-b880-e4c3a750e3f9
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000202 — Merrimack County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Merrimack County Courthouse: free-standing 2-story buff brick/white granite, 3-bay main block flanked lower 2-bay wings, paneled brick parapet/pedestals screening truncated hip roofs, hooded interior chimneys, 10 banded brick pilasters granite capitals, recessed central entrance semicircular granite arch colonnettes/frieze/pediment, paired 1/1 sash granite lintels/sills, large courtroom windows outer bays. Photo 1 viewed.

## Match decision

Identity: confident. Top 45d49942 score90 point-in-footprint 1068m2; confident.
Chosen GERS `45d49942-ad87-43c5-bf2c-f201e069da91` v2, score 90.0, dist 0.0 m, area 1068.0 m².
Anchor = footprint ring vertex-mean (-71.538606900, 43.209920600), never the NRHP point [-71.53846326199994, 43.209901082000044].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof form per nomination (u at 23°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps as documented; lettering not modelled.
5. Fix: wing fronts recessed behind main, giant right/rear wing shrunk to compact 2-bay wing inside complex footprint (rear additions not modelled), paneled parapet/pedestals screening truncated hips, 10 pilasters, paired wing sash with granite lintels, hooded chimneys. Judge 2.40 HELD largest discrepancy addressed; awaiting re-judge.

Heights eave 9.5 m / total 11.5 m from nomination form, stated
dimensions and photo proportion. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient (or text-only where noted).

## Judge reviews

# Judge review — 79000202 Merrimack County Courthouse
Judge agent: faf2562c-5b61-4729-bcad-e346b41dab20 (separate judge)
Scores: M/O/F/Mat/FP = 2/3/2/3/2 = 2.40
Final scores: 2/3/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: Align wing fronts flush/recessed behind main block, shrink the giant right/rear wing, and add paneled parapet screening the truncated hips plus 10 pilasters and paired sash.
footprintProblem: complex
Buff-brick/white-granite palette, 3-bay main block, arched centre entrance with pediment and lower wings are recognisable from photo/text.
Facade geometry is broken: right wing front protrudes ~3.8 m ahead of main block and wings are 26-37 m deep, filling a 1068 m2 complex outline rather than the compact courthouse in the photo.
Signature paneled brick parapet/pedestals screening truncated hip roofs absent, exposing full hips; only 6 pilasters (text: 10), wing windows single not paired, wing/hooded chimneys missing.
Point-in-footprint identity is confident, but footprint is a complex including rear additions modelled as courthouse mass.

## Re-judge after stage 5
Re-judge scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Wing widths are grossly asymmetric (3.6 m vs 9 m) and hips/chimneys still rise well above the parapet/stated 11.5 m total; verify wing plan against photo/footprint and lower roof/chimneys behind parapet.
footprintProblem: complex
Improvement from 2.40: wing fronts recessed, giant rear wing shrunk, paneled parapet/pedestals, 10 pilasters, paired sash and hooded chimneys now present with regular openings.
Regression/limit: model occupies only front part of the 1068 m2 complex outline and the asymmetric wings do not read as the photo's flanking wings; buff/granite palette remains flat.
