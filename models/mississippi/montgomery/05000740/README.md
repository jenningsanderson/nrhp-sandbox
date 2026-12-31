---
nrhp_ref: '05000740'
name: Immanuel Episcopal Church
state: mississippi
county: montgomery
city: Winona
address: 416 Summit St.
gers_id: ccbf079a-1191-40f0-824a-4b1c165735aa
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.7338298
lat: 33.4828772
eave_height_m: 5.2
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000740.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000740.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000740
sculpt: sculpt.py
anchor:
  lon: -89.7338298
  lat: 33.4828772
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000004be48233f86e56c0b4b2d881cebd4040c3459330f86e56c051b758f6c9bd4040d5e76a2bf66e56c039758afac9bd40409426ef2df66e56c0138dff4ccebd40400586ac6ef56e56c03d0cad4ecebd404065a5ee6ff56e56c03086cd5bd0bd4040a67ad745f66e56c09bc6f65ad0bd40403b3aae46f66e56c0beb04687d1bd404099f7938cf76e56c00072c284d1bd4040cf97288cf76e56c0240626dcd0bd40409e9a26c7f86e56c066c7a1d9d0bd40403f7be4c5f86e56c01ff30181cebd40404be48233f86e56c0b4b2d881cebd4040
  bbox:
  - -89.7339342
  - 33.4827259
  - -89.73373
  - 33.4829568
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 60ea0aee-f6e9-49e4-a44f-a7582ef0252f
  judge_agent: 971fcd15-1400-4d33-8ab3-f410b13b5b2a
  fix_agent: 1a78643c-29fe-4844-896e-a7d66cc4d6eb
  rejudge_agent: 31b52b17-f9a3-48c0-95a6-f7add1207046
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000740 — Immanuel Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (= candidate, materials/refinement);
`rounds/render.png` rendered for sculptor check.
Status held: stage-5 fix done, awaiting independent re-judge; tower footprint merged in outline. Judge scores/verdict in JUDGE.md (HELD).

## Evidence

1909 Gothic Revival brick church, slate roof; rectangular N-S nave, steep gable, small E/W transepts, gabled chancel north (cruciform); square tower projecting west from SW corner with octagonal spire, lower brick/upper wood, pointed-arch double doors S+W flanked by sloped buttresses, paired pointed openings + quatrefoil panel above; south gable large stained-glass window flanked by 2 pointed, quatrefoil above, stickwork peak, cross finial; 5 pointed windows east, 4 west; transept tracery windows; 2 stickwork dormers per roof side. Text+Photos PDF read/viewed.

## Match decision

ccbf079a score 90.0 point-in-footprint; cruciform outline 19.0x25.5 m matches nave+transepts; tower merged into west transept bump in ML outline, placed at SW corner per text/photos. Chosen GERS `ccbf079a-1191-40f0-824a-4b1c165735aa` v4 (Overture 2026-12-16.0,
sources ['Microsoft ML Buildings'], footprint area 336 m2). Anchor is the
footprint ring vertex-mean (-89.7338298, 33.4828772),
verified: false.

## Model

Frame u 11.4 m at 180 deg, v depth 25.5 m, principal facade
at +v. Eave 5.2 m, total 9.5 m from nomination description
and photo proportion (Overture ML height not used). Palette wall [0.42, 0.26, 0.22, 1],
roof [0.32, 0.34, 0.38, 1], accent [0.85, 0.8, 0.7, 1], texture brick.
Lettering/signage not modeled. Gaps and inference are flagged in the held
reason and match decision above; uncertainty is labeled, not smoothed.

## Stage 5 fix round

Independent judge (stage-4 gate) scored this HELD; largest discrepancy and fixes are in `JUDGE.md`. Stage 5 addresses it: tower attached to nave SW corner (overlap, no gap), split lower-brick/upper-wood stages, paired pointed openings + quatrefoil retained, sloped buttresses, octagonal spire + cross; transepts reduced to outline width; south-gable/side windows moved onto nave walls; stained glass darkened. Regression/detail pass: window/bay rhythm kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. `candidate.gltf` == `rounds/stage-5.gltf` (hash-verified); `rounds/render.png` re-rendered. Still HELD awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — 05000740 Immanuel Episcopal Church (Montgomery County, Mississippi)

Judge: independent of sculptor (sculptor_agent 60ea0aee-f6e9-49e4-a44f-a7582ef0252f); did not sculpt.
Method: Sec.7/nomination text + NPS photos in nps-cache/tranche5-work (photos not digitized where noted), candidate.gltf rendered at azimuths 45/135/225/315 and compared; stage-1/2/3 regression + detail pass. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/2.5/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Tower reads detached from the nave SW corner with a visible gap and is brick full-height; nomination/photos show lower brick + upper wood tower with paired pointed openings/quatrefoil, attached to cruciform nave. Model 20.5x30.5 m overshoots 19.0x25.5 m outline.
footprintProblem: merged

## Fixes required
1. Attach tower to nave/transept, split brick/wood tower stages, add buttresses, paired pointed openings, quatrefoil, cross finial.
2. Reduce plan to outline; clarify transept/chancel roof intersections and stickwork dormers.

## Regression / detail pass
Pointed openings regular where visible; no window regression. Spire is a spire (not statue/finial confusion) but too plain/pyramidal vs octagonal. Stage tris 74/570/840, candidate=stage-3.

## Independent re-judge — stage 5

Re-judge: independent, did not sculpt/judge/fix this model. Method: SKILL-main.md rubric (massing/roof, openings/bays, features, materials/color, footprint fit); README evidence + Sec.7/nomination text and NPS photos in nps-cache (not-digitized/text-embedded noted in README), stage-5 candidate rendered at azimuths 45/135/225/315 vs stage-3 az45 for regression/detail pass; painter-sort diagonal/X artefacts and untextured render walls not penalised, materials judged from palette/texture. candidate.gltf == rounds/stage-5.gltf (hash-verified in judge sheets). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Merged tower+nave footprint caps fit; tower is now attached with brick/wood stages, buttresses, paired openings/quatrefoil and octagonal spire+cross, yet south stained-glass/quatrefoil and stickwork dormers remain weakly legible.
footprintProblem: merged

Regression / detail pass: No regression: pointed openings regular, spire is a spire with cross finial; transept/chancel intersections clearer than stage 3.
