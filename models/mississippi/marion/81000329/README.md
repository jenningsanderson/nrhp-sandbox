---
nrhp_ref: '81000329'
name: U.S. Post Office
state: mississippi
county: marion
city: Columbia
address: 815 Main St.
gers_id: 95cc48b0-c40a-47c8-9450-e131669c3c47
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.8356727
lat: 31.2543778
eave_height_m: 6.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000329.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000329.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000329
sculpt: sculpt.py
anchor:
  lon: -89.8356727
  lat: 31.2543778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000853243997c7556c07ab0202812413f40a8ac01a57c7556c0563fdb0f1d413f40e5f8fc8b7b7556c07ab9991b1d413f405c5a0d897b7556c0f9e6edbe19413f40aa70ba1b7a7556c0705f07ce19413f40330faa1e7a7556c07ab9991b1d413f40c8444ab3797556c0f736a2201d413f4051e339b6797556c00191346e20413f40b6662b2f797556c07e0e3d7320413f4027c34c36797556c04595ab6928413f407febd4a67b7556c0d421815028413f40c1ac50a47b7556c0050eb27625413f4025581cce7c7556c0b714466925413f40c638dacc7c7556c0b2e77cc223413f40fb31f7da7d7556c0b8ec6bb823413f40b45483d57d7556c0c7c672011e413f407e41c17b7d7556c044447b061e413f40c0023d797d7556c07ab0202812413f40853243997c7556c07ab0202812413f40
  bbox:
  - -89.8358066
  - 31.2541833
  - -89.8355215
  - 31.2545229
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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

# 81000329 — U.S. Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (= candidate, materials/refinement);
`rounds/render.png` rendered for sculptor check.
Status held: stage-5 fix done, awaiting independent re-judge; footprint includes rear platform. Judge scores/verdict in JUDGE.md (HELD).

## Evidence

1931 Beaux Arts Classical post office, 1 full story + limestone basement/water table, granite stairs with iron rails, wide limestone frieze/cornice, brick parapet with limestone coping + balustrade over lobby bays, flat built-up roof hidden; street facade 5-bay central pavilion + setback 2 bays each side, rectangular portico 4 limestone Doric columns over 3 central bays, fluted pilasters behind; tall wood casement windows with carved limestone lintels/sills/panels; central doorway limestone surround, metal-grill transom, cast eagle above (lettering/eagle simplified, not modeled); south facade 5 bays, north 3, rear mailing platform west. Text+Photos PDF read/viewed.

## Match decision

95cc48b0 score 90.0 point-in-footprint; outline 27.1x37.5 m includes rear platform/setbacks, historic block modeled inside it. Chosen GERS `95cc48b0-c40a-47c8-9450-e131669c3c47` v2 (Overture 2026-12-16.0,
sources ['OpenStreetMap', 'Microsoft ML Buildings'], footprint area 551 m2). Anchor is the
footprint ring vertex-mean (-89.8356727, 31.2543778),
verified: false.

## Model

Frame u 30 m at -90 deg, v depth 19 m, principal facade
at +v. Eave 6.8 m, total 7.6 m from nomination description
and photo proportion (Overture ML height not used). Palette wall [0.58, 0.36, 0.3, 1],
roof [0.55, 0.55, 0.56, 1], accent [0.88, 0.84, 0.76, 1], texture brick.
Lettering/signage not modeled. Gaps and inference are flagged in the held
reason and match decision above; uncertainty is labeled, not smoothed.

## Stage 5 fix round

Independent judge (stage-4 gate) scored this HELD; largest discrepancy and fixes are in `JUDGE.md`. Stage 5 addresses it: parapet-hidden flat roof (perimeter brick parapet + limestone coping, no hip slab), wide limestone frieze/cornice, balustrade over lobby bays; 4 limestone Doric columns over 3 central bays with entablature tied to pavilion, 5-bay pavilion + 2-bay setbacks, tall casements dark-glazed, granite stairs; rear platform attached. Eagle/lettering simplified-absent, noted. Regression/detail pass: window/bay rhythm kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. `candidate.gltf` == `rounds/stage-5.gltf` (hash-verified); `rounds/render.png` re-rendered. Still HELD awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — 81000329 U.S. Post Office (Marion County, Mississippi)

Judge: independent of sculptor (sculptor_agent 60ea0aee-f6e9-49e4-a44f-a7582ef0252f); did not sculpt.
Method: Sec.7/nomination text + NPS photos in nps-cache/tranche5-work (photos not digitized where noted), candidate.gltf rendered at azimuths 45/135/225/315 and compared; stage-1/2/3 regression + detail pass. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 2.5/3/2.5/3/2.5 = 2.70
Verdict: HELD
Largest discrepancy: CRITICAL roof: large hip/pyramid slab overhangs block; nomination is flat built-up roof hidden behind brick parapet/limestone coping/balustrade, wide limestone frieze/cornice. Portico columns thin, entablature floating; rear platform detached slab.
footprintProblem: too-big

## Fixes required
1. Replace hip slab with parapet-hidden flat roof, frieze/cornice, balustrade over lobby bays.
2. 4 limestone Doric columns over 3 central bays, 5-bay pavilion + 2-bay setbacks, tall casements with limestone lintels, granite stairs; attach rear platform.

## Regression / detail pass
Bay rhythm plausible; eagle/lettering simplified-absent is acceptable if noted. Stage tris 56/556/1172, candidate=stage-3.

## Independent re-judge — stage 5

Re-judge: independent, did not sculpt/judge/fix this model. Method: SKILL-main.md rubric (massing/roof, openings/bays, features, materials/color, footprint fit); README evidence + Sec.7/nomination text and NPS photos in nps-cache (not-digitized/text-embedded noted in README), stage-5 candidate rendered at azimuths 45/135/225/315 vs stage-3 az45 for regression/detail pass; painter-sort diagonal/X artefacts and untextured render walls not penalised, materials judged from palette/texture. candidate.gltf == rounds/stage-5.gltf (hash-verified in judge sheets). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Footprint includes rear mailing platform capping fit; parapet-hidden flat roof, limestone frieze/cornice and 4 Doric columns fix the hip slab, but balustrade/frieze reads as lattice/scaffold and eagle/lettering absent (noted).
footprintProblem: too-big

Regression / detail pass: No regression: 5-bay pavilion + 2-bay setbacks and tall casements regular, rear platform attached.
