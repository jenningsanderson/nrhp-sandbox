---
nrhp_ref: '71000457'
name: Ford House
state: mississippi
county: marion
city: Sandy Hook
address: S of Sandy Hook on Old Columbia-Covington Rd.
gers_id: 90974915-131d-4532-9cbb-423f64d67245
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.7868036
lat: 31.0126165
eave_height_m: 6.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000457.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000457.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000457
sculpt: sculpt.py
anchor:
  lon: -89.7868036
  lat: 31.0126165
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000716193eb5c7256c0092d90453f033f40d7b90e7a5b7256c04b47ef0a33033f4091ce650f597256c0a39aed6536033f402b76ea805a7256c061808ea042033f40716193eb5c7256c0092d90453f033f40
  bbox:
  - -89.7869214
  - 31.0124976
  - -89.7866858
  - 31.0127354
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 60ea0aee-f6e9-49e4-a44f-a7582ef0252f
  judge_agent: 971fcd15-1400-4d33-8ab3-f410b13b5b2a
  fix_agent: 1a78643c-29fe-4844-896e-a7d66cc4d6eb
  rejudge_agent: 31b52b17-f9a3-48c0-95a6-f7add1207046
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000457 — Ford House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (= candidate, materials/refinement);
`rounds/render.png` rendered for sculptor check.
Status held: stage-5 fix done, awaiting independent re-judge; ML footprint oversize. Judge scores/verdict in JUDGE.md (HELD).

## Evidence

c.1810 raised vernacular house, 2.5-story, ~50 ft wide incl. overhangs; 1st-story clay brick base with ~2 ft walls, upper 1.5 stories heart-pine clapboard ash-gray, composition roof, chimneys both ends; overhanging 2nd-floor porches front (west, original front facing Pearl River) and back (east, full length, handmade rails, center gate), west porch enclosed at ends leaving ~12-ft center gallery, open covered patios beneath, straight-run exterior stairs both sides to 2nd floor; east 2nd-floor windows 9/9 (4), others 3/1. Barn NW not modeled. Text+Photos PDF read/viewed.

## Match decision

90974915 score 16.2, 23.8 m from NRHP point, only house-size candidate; ML rectangle 22.5x26.3 m diagonal is oversize (porches/trees merged), model 15.2 m width per nomination inside it. Anchor unverified. Chosen GERS `90974915-131d-4532-9cbb-423f64d67245` v4 (Overture 2026-12-16.0,
sources ['Microsoft ML Buildings'], footprint area 338 m2). Anchor is the
footprint ring vertex-mean (-89.7868036, 31.0126165),
verified: false.

## Model

Frame u 15.2 m at 124 deg, v depth 13 m, principal facade
at +v. Eave 6.4 m, total 8.8 m from nomination description
and photo proportion (Overture ML height not used). Palette wall [0.62, 0.38, 0.3, 1],
roof [0.4, 0.4, 0.42, 1], accent [0.85, 0.82, 0.75, 1], texture clapboard.
Lettering/signage not modeled. Gaps and inference are flagged in the held
reason and match decision above; uncertainty is labeled, not smoothed.

## Stage 5 fix round

Independent judge (stage-4 gate) scored this HELD; largest discrepancy and fixes are in `JUDGE.md`. Stage 5 addresses it: upper story walled in ash-gray clapboard over clay-brick base (palette corrected); west porch ends enclosed leaving ~12 ft center gallery, east full porch with handmade rails + center gate; 9/9 east vs 3/1 other windows differentiated; brick end chimneys; plan ~50 ft wide inside oversize diagonal footprint. Regression/detail pass: window/bay rhythm kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. `candidate.gltf` == `rounds/stage-5.gltf` (hash-verified); `rounds/render.png` re-rendered. Still HELD awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — 71000457 Ford House (Marion County, Mississippi)

Judge: independent of sculptor (sculptor_agent 60ea0aee-f6e9-49e4-a44f-a7582ef0252f); did not sculpt.
Method: Sec.7/nomination text + NPS photos in nps-cache/tranche5-work (photos not digitized where noted), candidate.gltf rendered at azimuths 45/135/225/315 and compared; stage-1/2/3 regression + detail pass. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 2.5/2.5/2.5/2.5/2 = 2.40
Verdict: HELD
Largest discrepancy: Upper 1.5 stories read as open porch on both long sides; nomination/photo: clay-brick 1st-story base, ash-gray clapboard upper walls, west porch enclosed at ends with ~12-ft center gallery, east full porch. Model square-ish 20.2x20.9 m in oversize diagonal ML footprint.
footprintProblem: too-big

## Fixes required
1. Wall the upper story in ash-gray clapboard over brick base; enclose west porch ends.
2. Correct plan proportions (~50 ft wide incl. overhangs), handmade rails/center gate, exterior stairs, end chimneys in brick.

## Regression / detail pass
9/9 east vs 3/1 other windows not differentiated. Stage tris 22/398/1398, candidate=stage-3; stage-3 complexity (stairs/rails) is evidenced, walls are the gap.

## Independent re-judge — stage 5

Re-judge: independent, did not sculpt/judge/fix this model. Method: SKILL-main.md rubric (massing/roof, openings/bays, features, materials/color, footprint fit); README evidence + Sec.7/nomination text and NPS photos in nps-cache (not-digitized/text-embedded noted in README), stage-5 candidate rendered at azimuths 45/135/225/315 vs stage-3 az45 for regression/detail pass; painter-sort diagonal/X artefacts and untextured render walls not penalised, materials judged from palette/texture. candidate.gltf == rounds/stage-5.gltf (hash-verified in judge sheets). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3.5/3/2 = 2.90
Verdict: HELD
Largest discrepancy: Oversize diagonal ML footprint caps fit; upper story is now walled ash-gray over brick base with west porch ends enclosed/~12-ft gallery and east full porch, but roof/porch proportions and open-patio base still read heavy vs photo.
footprintProblem: too-big

Regression / detail pass: No regression: 9/9 east vs 3/1 other windows differentiated, stairs/rails/gate evidenced; brick end chimneys present.
