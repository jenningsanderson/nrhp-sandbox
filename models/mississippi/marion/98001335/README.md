---
nrhp_ref: '98001335'
name: Lampton--Thompson--Bourne House
state: mississippi
county: marion
city: Columbia
address: 423 Church St.
gers_id: 8866b202-d00c-458a-9e3b-ccd2489ef1b9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.8308403
lat: 31.2537649
eave_height_m: 5.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001335.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001335.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001335
sculpt: sculpt.py
anchor:
  lon: -89.8308403
  lat: 31.2537649
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000097a13bd22a7556c0ccf8ad8cfc403f4042c81e462d7556c0bb31981afc403f40600fdc372d7556c087fc3383f8403f4095229e912d7556c0e6046d72f8403f400135b56c2d7556c015a86a27ef403f4020fb0f9f2a7556c0c76647aaef403f4097a13bd22a7556c0ccf8ad8cfc403f40
  bbox:
  - -89.8309063
  - 31.2536492
  - -89.8307264
  - 31.2538536
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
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

# 98001335 — Lampton--Thompson--Bourne House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (= candidate, materials/refinement);
`rounds/render.png` rendered for sculptor check.
Status held: stage-5 fix done, awaiting independent re-judge; reassigned from fragment candidate. Judge scores/verdict in JUDGE.md (HELD).

## Evidence

Queen Anne/Colonial Revival 1-story weatherboard house, gable-on-hip roof steep hip belcast eaves truncated by metal balustrade with ball finials, irregular massing, continuous brick foundation; south facade 3 bays: left projecting hip-roofed bay window, central entry porch projecting from front gable, eastern clipped-corner bay under wrap porch across south + part east (shallow hipped roof, tripled round Ionic columns on paneled bases at entry, turned-spindle balustrade, cutwork brackets); front gable Palladian window in arched recess, sawtooth shingle facing, round-arch center window; entry door bevelled lights + leaded sidelights; 1/1 windows; east/west 4 bays + gabled dormers, projecting bays, chimneys; rear ell + enclosed porch. Text+Photos PDF read/viewed.

## Match decision

Top candidate 9faa7c01 (53 m2) rejected as fragment/porch; 8866b202 (343 m2, 17.1x22.6 m, h5.40, 12.3 m) is house-size footprint at 423 Church St incl. wrap porch/rear ell. Anchor unverified. Chosen GERS `8866b202-d00c-458a-9e3b-ccd2489ef1b9` v2 (Overture 2026-12-16.0,
sources ['OpenStreetMap', 'Microsoft ML Buildings'], footprint area 343 m2). Anchor is the
footprint ring vertex-mean (-89.8308403, 31.2537649),
verified: false.

## Model

Frame u 16 m at 180 deg, v depth 13 m, principal facade
at +v. Eave 5.2 m, total 8.6 m from nomination description
and photo proportion (Overture ML height not used). Palette wall [0.92, 0.88, 0.78, 1],
roof [0.34, 0.34, 0.36, 1], accent [0.3, 0.38, 0.34, 1], texture weatherboard.
Lettering/signage not modeled. Gaps and inference are flagged in the held
reason and match decision above; uncertainty is labeled, not smoothed.

## Stage 5 fix round

Independent judge (stage-4 gate) scored this HELD; largest discrepancy and fixes are in `JUDGE.md`. Stage 5 addresses it: south 3-bay composition legible: projecting hip bay, central entry porch with tripled Ionic columns on paneled bases + spindle balustrade/brackets, clipped-corner bay under wrap porch; Palladian window in arched recess with sawtooth-shingle gable; gable-on-hip belcast roof with metal balustrade + ball finials; dormers/projecting bays, rear ell; brick chimneys (not green), weatherboard walls with dark-glazed openings on main facade. Regression/detail pass: window/bay rhythm kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. `candidate.gltf` == `rounds/stage-5.gltf` (hash-verified); `rounds/render.png` re-rendered. Still HELD awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — 98001335 Lampton--Thompson--Bourne House (Marion County, Mississippi)

Judge: independent of sculptor (sculptor_agent 60ea0aee-f6e9-49e4-a44f-a7582ef0252f); did not sculpt.
Method: Sec.7/nomination text + NPS photos in nps-cache/tranche5-work (photos not digitized where noted), candidate.gltf rendered at azimuths 45/135/225/315 and compared; stage-1/2/3 regression + detail pass. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Walls read blank, south 3-bay composition (projecting hip bay, central entry porch/front gable Palladian, clipped-corner bay under wrap porch) not legible; chimneys green. Reassigned from fragment candidate, anchor unverified.
footprintProblem: reassigned

## Fixes required
1. Legible south bays, Palladian window in arched recess/sawtooth shingle, tripled Ionic columns on paneled bases, spindle balustrade/brackets.
2. Gable-on-hip belcast roof + metal balustrade/ball finials, dormers/projecting bays E/W, rear ell; brick chimneys, weatherboard color.

## Regression / detail pass
Roof complexity evidenced, not regression; window regularity unverifiable on blank walls. Stage tris 42/334/1208, candidate=stage-3.

## Independent re-judge — stage 5

Re-judge: independent, did not sculpt/judge/fix this model. Method: SKILL-main.md rubric (massing/roof, openings/bays, features, materials/color, footprint fit); README evidence + Sec.7/nomination text and NPS photos in nps-cache (not-digitized/text-embedded noted in README), stage-5 candidate rendered at azimuths 45/135/225/315 vs stage-3 az45 for regression/detail pass; painter-sort diagonal/X artefacts and untextured render walls not penalised, materials judged from palette/texture. candidate.gltf == rounds/stage-5.gltf (hash-verified in judge sheets). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Reassigned footprint/anchor unverified caps fit; south 3-bay composition, Palladian gable, tripled Ionic columns, spindle balustrade and roof balustrade/ball finials now legible with brick chimneys, but side/rear walls remain plain and windows sparse.
footprintProblem: reassigned

Regression / detail pass: No regression: roof complexity evidenced, dormers/projecting bays present; no irregular-window regression.
