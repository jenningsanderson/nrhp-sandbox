---
nrhp_ref: '79001332'
name: Wisteria Hotel
state: mississippi
county: montgomery
city: Winona
address: Central Ave.
gers_id: f26ce94b-223b-4fb0-9540-e976bde13234
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.7267372
lat: 33.4824378
eave_height_m: 10.2
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001332.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001332.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001332
sculpt: sculpt.py
anchor:
  lon: -89.7267372
  lat: 33.4824378
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d0d78750806e56c04668ba8dbcbd4040beb1b15c806e56c06ec1525dc0bd4040f9c08eff826e56c027cdd545c0bd4040db79d10d836e56c0f5087fd0c4bd4040741eba45856e56c095d233bdc4bd4040a48b4d2b856e56c0a03df262bcbd4040d0d78750806e56c04668ba8dbcbd4040
  bbox:
  - -89.7268843
  - 33.4823116
  - -89.7265817
  - 33.4825688
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 60ea0aee-f6e9-49e4-a44f-a7582ef0252f
  judge_agent: 971fcd15-1400-4d33-8ab3-f410b13b5b2a
  fix_agent: 1a78643c-29fe-4844-896e-a7d66cc4d6eb
  rejudge_agent: 31b52b17-f9a3-48c0-95a6-f7add1207046
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001332 — Wisteria Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (= candidate, materials/refinement);
`rounds/render.png` rendered for sculptor check.
Status held: stage-5 fix done, awaiting independent re-judge; footprint merges annex, galleries absent at nomination. Judge scores/verdict in JUDGE.md (HELD).

## Evidence

1910 Neoclassical frame hotel, 3.5-story, 7 bays west facade x 11 bays N/S, truncated hip roof, oversized central gabled dormer with Palladian window + boxed cornice returns, 2 smaller gabled dormers, central gabled section south roofline; triple-tiered gallery around facade+south NO LONGER EXTANT at 1979 nomination (modeled without galleries, reconstruction was planned); 1.5-story gable annex ~20 ft at SE end of east elevation + small gabled tower. Text+Photos PDF read/viewed (1979 photos show galleries removed).

## Match decision

f26ce94b score 39.7, 0.3 m from NRHP point; outline 28.1x28.4 m near-square ML merges annex, model 19x26 m per bay counts inside it. Chosen GERS `f26ce94b-223b-4fb0-9540-e976bde13234` v4 (Overture 2026-12-16.0,
sources ['Microsoft ML Buildings'], footprint area 546 m2). Anchor is the
footprint ring vertex-mean (-89.7267372, 33.4824378),
verified: false.

## Model

Frame u 19 m at 90 deg, v depth 26 m, principal facade
at +v. Eave 10.5 m, total 13.5 m from nomination description
and photo proportion (Overture ML height not used). Palette wall [0.9, 0.87, 0.8, 1],
roof [0.36, 0.36, 0.38, 1], accent [0.3, 0.34, 0.3, 1], texture weatherboard.
Lettering/signage not modeled. Gaps and inference are flagged in the held
reason and match decision above; uncertainty is labeled, not smoothed.

## Stage 5 fix round

Independent judge (stage-4 gate) scored this HELD; largest discrepancy and fixes are in `JUDGE.md`. Stage 5 addresses it: truncated hip rebuilt as slopes to flat deck at lower total height (3.5 stories); central dormer at photo scale with Palladian window + boxed returns, smaller dormers bay-aligned, south central dormer; 7x11 bay rhythm retained; SE annex + small tower distinct; galleries correctly absent per 1979 nomination. Regression/detail pass: window/bay rhythm kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. `candidate.gltf` == `rounds/stage-5.gltf` (hash-verified); `rounds/render.png` re-rendered. Still HELD awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — 79001332 Wisteria Hotel (Montgomery County, Mississippi)

Judge: independent of sculptor (sculptor_agent 60ea0aee-f6e9-49e4-a44f-a7582ef0252f); did not sculpt.
Method: Sec.7/nomination text + NPS photos in nps-cache/tranche5-work (photos not digitized where noted), candidate.gltf rendered at azimuths 45/135/225/315 and compared; stage-1/2/3 regression + detail pass. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3.5/2.5/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Roof/dormers: truncated hip reads as gable slab, oversized central dormer lacks Palladian window/boxed returns and dormers sit on ridge; height 15.8 m too tall for 3.5 stories. Footprint merges annex (546 m2). Galleries correctly absent per 1979 nomination.
footprintProblem: too-big

## Fixes required
1. Rebuild truncated hip + central/south dormers at photo scale/positions; lower total height.
2. 7-bay west x 11-bay N/S rhythm retained; model SE annex + small tower distinctly, not merged.

## Regression / detail pass
Window grid regular - no irregular-window regression; dormer detail is the defect. Stage tris 40/1688/2056, candidate=stage-3.

## Independent re-judge — stage 5

Re-judge: independent, did not sculpt/judge/fix this model. Method: SKILL-main.md rubric (massing/roof, openings/bays, features, materials/color, footprint fit); README evidence + Sec.7/nomination text and NPS photos in nps-cache (not-digitized/text-embedded noted in README), stage-5 candidate rendered at azimuths 45/135/225/315 vs stage-3 az45 for regression/detail pass; painter-sort diagonal/X artefacts and untextured render walls not penalised, materials judged from palette/texture. candidate.gltf == rounds/stage-5.gltf (hash-verified in judge sheets). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/4/3/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Footprint merges SE annex (546 m2) capping fit; truncated hip rebuilt lower with Palladian central dormer and 7x11 bay rhythm, but dormers remain small and total height still tall for 3.5 stories; galleries correctly absent per 1979 nomination.
footprintProblem: too-big

Regression / detail pass: No regression: window grid regular, annex/tower distinct; dormer scale is detail gap, not irregularity.
