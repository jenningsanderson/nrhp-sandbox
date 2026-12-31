---
nrhp_ref: 00001059
name: Stafford's Wells Hotel
state: mississippi
county: montgomery
city: Winona
address: MS 1
gers_id: 3bba3a67-30d8-4eca-9e9a-071b9417e958
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.7286705
lat: 33.4411795
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001059.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001059.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001059
sculpt: sculpt.py
anchor:
  lon: -89.7286705
  lat: 33.4411795
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000013b70a62a06e56c07973b8567bb840407023658ba46e56c0cdcd37a27bb840409ad024b1a46e56c0edb60bcd75b840403d64ca87a06e56c09a5c8c8175b8404013b70a62a06e56c07973b8567bb84040
  bbox:
  - -89.728802
  - 33.441086
  - -89.728539
  - 33.441273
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

# 00001059 — Stafford's Wells Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (= candidate, materials/refinement);
`rounds/render.png` rendered for sculptor check.
Status held: stage-5 fix done, awaiting independent re-judge; ML footprint oversize. Judge scores/verdict in JUDGE.md (HELD).

## Evidence

1890 Late Victorian Stick/Eastlake 2-story frame hotel, vertical flush-board siding, brick pier foundation, front-gable roof, plan 55x65 ft incl. porch; 2-story porch wraps west front+north+south with hipped porch roof, posts/columns, hourglass balusters; front gable trio of windows, faux half-timbering, herringbone board, quarter sunbursts; 5 tall 4/4 windows 2nd floor N/S/W, center west door to porch; 1-story lean-to east; interior corbelled chimney. Text+Photos PDF read/viewed.

## Match decision

Top candidate 3bba3a67 score 38.4, 1.6 m from NRHP point; ML rectangle 24.4x20.7 m is oversize vs 16.8x19.8 m plan incl. porch, model rooted inside it. Chosen GERS `3bba3a67-30d8-4eca-9e9a-071b9417e958` v4 (Overture 2026-12-16.0,
sources ['Microsoft ML Buildings'], footprint area 465 m2). Anchor is the
footprint ring vertex-mean (-89.7286705, 33.4411795),
verified: false.

## Model

Frame u 17 m at 90 deg, v depth 20 m, principal facade
at +v. Eave 6.6 m, total 9.8 m from nomination description
and photo proportion (Overture ML height not used). Palette wall [0.92, 0.88, 0.78, 1],
roof [0.45, 0.42, 0.4, 1], accent [0.25, 0.3, 0.28, 1], texture flush-board.
Lettering/signage not modeled. Gaps and inference are flagged in the held
reason and match decision above; uncertainty is labeled, not smoothed.

## Stage 5 fix round

Independent judge (stage-4 gate) scored this HELD; largest discrepancy and fixes are in `JUDGE.md`. Stage 5 addresses it: plan shrunk to nomination 55x65 ft incl. porch inside oversize ML rectangle; windows moved onto main walls (were at porch edge); front-gable trio + sunburst discs + half-timber/herringbone bands; denser hourglass-baluster rails; lean-to walled volume with door. Regression/detail pass: window/bay rhythm kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. `candidate.gltf` == `rounds/stage-5.gltf` (hash-verified); `rounds/render.png` re-rendered. Still HELD awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — 00001059 Stafford's Wells Hotel (Montgomery County, Mississippi)

Judge: independent of sculptor (sculptor_agent 60ea0aee-f6e9-49e4-a44f-a7582ef0252f); did not sculpt.
Method: Sec.7/nomination text + NPS photos in nps-cache/tranche5-work (photos not digitized where noted), candidate.gltf rendered at azimuths 45/135/225/315 and compared; stage-1/2/3 regression + detail pass. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Model plan 21.7x21.4 m overshoots the nomination 55x65 ft (16.8x19.8 m incl. porch) and sits in a 465 m2 ML rectangle; front-gable Stick/Eastlake detail (half-timbering, herringbone, sunbursts, trio) is absent, gable reads plain.
footprintProblem: too-big

## Fixes required
1. Shrink plan to nomination dimensions inside the oversize footprint; do not fill the ML rectangle.
2. Add front-gable trio + half-timber/sunburst detail and hourglass balusters; make lean-to a walled east volume, not a slab.

## Regression / detail pass
Window rhythm regular on N/S/W, no irregular-window regression; stage tris 48/600/2636, candidate=stage-3. Detail: chimney present, signage correctly absent.

## Independent re-judge — stage 5

Re-judge: independent, did not sculpt/judge/fix this model. Method: SKILL-main.md rubric (massing/roof, openings/bays, features, materials/color, footprint fit); README evidence + Sec.7/nomination text and NPS photos in nps-cache (not-digitized/text-embedded noted in README), stage-5 candidate rendered at azimuths 45/135/225/315 vs stage-3 az45 for regression/detail pass; painter-sort diagonal/X artefacts and untextured render walls not penalised, materials judged from palette/texture. candidate.gltf == rounds/stage-5.gltf (hash-verified in judge sheets). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Oversize ML footprint/placement still caps fit; main roof reads as a broad hip slab over the front gable and porch posts/balusters are thinner/sparser than the photo, despite plan shrink to 55x65 ft, gable trio/sunbursts and walled lean-to.
footprintProblem: too-big

Regression / detail pass: Stage-3->5 improvement, no regression: windows moved to main walls, regular rhythm kept, lean-to walled; sunburst discs are crude but evidenced.
