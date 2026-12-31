---
nrhp_ref: '90001077'
name: Purnell, James C., House
state: mississippi
county: montgomery
city: Winona
address: 504 Summit St.
gers_id: 9ade911f-a4c6-4ce9-8a7b-65b97decc49f
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.7347707
lat: 33.4831967
eave_height_m: 7.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001077.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001077.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001077
sculpt: sculpt.py
anchor:
  lon: -89.7347707
  lat: 33.4831967
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000057a9ea2f056f56c0cad70a3fddbd40402cae3b27076f56c0a1b48185ddbd404091178854076f56c0f02f270ddabd4040c6b4801a086f56c01fe2d528dabd40403728ab33086f56c09ddbdf34d8bd40406265d938076f56c0326da411d8bd4040f01fc143076f56c033593739d7bd4040e58e4825066f56c04b6df310d7bd40404ab3791c066f56c0f754f3c1d7bd404075ab8ceb046f56c0bb6a5496d7bd40401b7a30ce046f56c0a208a9dbd9bd4040c8331e5b056f56c0023ff4eed9bd404057a9ea2f056f56c0cad70a3fddbd4040
  bbox:
  - -89.7348756
  - 33.4831258
  - -89.7346683
  - 33.4833228
publishable: false
footprint_problem: too-big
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

# 90001077 — Purnell, James C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (= candidate, materials/refinement);
`rounds/render.png` rendered for sculptor check.
Status held: stage-5 fix done, awaiting independent re-judge; footprint includes additions. Judge scores/verdict in JUDGE.md (HELD).

## Evidence

Greek Revival/Italianate I-house, 2-story frame weatherboard, slate roof, brick piers, 3x1 bay eave-oriented central-hall single-pile; central 1-bay pedimented tetrastyle portico, 4 colossal Greek Doric columns, bracketed frieze, circular jigsaw ventilator in tympanum; recessed paired doors + transom + sidelights; paired floor-length 4/4 windows with pedimented lintels + louvered blinds both levels flanking; upper central door onto 1-bay balcony with scroll brackets + jigsaw balustrade; bracketed cornice incomplete returns; 2 interior stuccoed chimneys; 1-story gabled rear wing, 2-story hipped west addition, kitchen via covered walkway. Text+Photos PDF read/viewed.

## Match decision

9ade911f score 37.9, 2.1 m from NRHP point, OSM outline 19.2x21.8 m includes rear wing + west addition; main I-house + simplified additions modeled inside it. Chosen GERS `9ade911f-a4c6-4ce9-8a7b-65b97decc49f` v1 (Overture 2026-12-16.0,
sources ['OpenStreetMap'], footprint area 279 m2). Anchor is the
footprint ring vertex-mean (-89.7347707, 33.4831967),
verified: false.

## Model

Frame u 15 m at 180 deg, v depth 8.5 m, principal facade
at +v. Eave 7.0 m, total 9.6 m from nomination description
and photo proportion (Overture ML height not used). Palette wall [0.95, 0.94, 0.9, 1],
roof [0.34, 0.36, 0.4, 1], accent [0.24, 0.3, 0.26, 1], texture weatherboard.
Lettering/signage not modeled. Gaps and inference are flagged in the held
reason and match decision above; uncertainty is labeled, not smoothed.

## Stage 5 fix round

Independent judge (stage-4 gate) scored this HELD; largest discrepancy and fixes are in `JUDGE.md`. Stage 5 addresses it: main gable roof distinct from portico pediment (reduced overhang, lower pediment ridge, bracketed frieze); 4 colossal Doric columns, circular ventilator in tympanum; balcony with scroll brackets + jigsaw balustrade; paired floor-length windows with pedimented lintels/blinds; rear wing, west hipped addition and kitchen walkway distinct with openings. Regression/detail pass: window/bay rhythm kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. `candidate.gltf` == `rounds/stage-5.gltf` (hash-verified); `rounds/render.png` re-rendered. Still HELD awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — 90001077 Purnell, James C., House (Montgomery County, Mississippi)

Judge: independent of sculptor (sculptor_agent 60ea0aee-f6e9-49e4-a44f-a7582ef0252f); did not sculpt.
Method: Sec.7/nomination text + NPS photos in nps-cache/tranche5-work (photos not digitized where noted), candidate.gltf rendered at azimuths 45/135/225/315 and compared; stage-1/2/3 regression + detail pass. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/2.5/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Main I-house roof reads hip and merges with portico pediment; nomination: eave-oriented 3x1 I-house, central 1-bay pedimented tetrastyle portico, upper door to balcony with jigsaw balustrade, circular/diamond ventilator. Additions are plain boxes in merged footprint.
footprintProblem: merged

## Fixes required
1. Gable main roof with bracketed cornice/incomplete returns; distinct pedimented portico, 4 colossal Doric columns.
2. Balcony + scroll brackets, paired floor-length 4/4 windows/pedimented lintels/blinds, ventilator; rear wing + west hipped addition + kitchen walkway distinctly.

## Regression / detail pass
Paired windows regular where visible. Stage tris 42/346/976, candidate=stage-3.

## Independent re-judge — stage 5

Re-judge: independent, did not sculpt/judge/fix this model. Method: SKILL-main.md rubric (massing/roof, openings/bays, features, materials/color, footprint fit); README evidence + Sec.7/nomination text and NPS photos in nps-cache (not-digitized/text-embedded noted in README), stage-5 candidate rendered at azimuths 45/135/225/315 vs stage-3 az45 for regression/detail pass; painter-sort diagonal/X artefacts and untextured render walls not penalised, materials judged from palette/texture. candidate.gltf == rounds/stage-5.gltf (hash-verified in judge sheets). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/4/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Merged footprint incl. additions caps fit; main gable now distinct from tetrastyle pedimented portico with circular ventilator, balcony/jigsaw balustrade and paired floor-length windows, but kitchen covered walkway reads detached/table-like.
footprintProblem: merged

Regression / detail pass: No regression: paired windows/blinds regular, rear wing/west hipped addition distinct; scroll brackets present.
