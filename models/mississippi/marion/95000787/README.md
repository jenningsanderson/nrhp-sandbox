---
nrhp_ref: '95000787'
name: Superintendent's Home at Columbia Training School
state: mississippi
county: marion
city: Columbia
address: 1730 MS 44
gers_id: e1c0d523-bbb1-4782-8272-40fb82b6020e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.8006709
lat: 31.265765
eave_height_m: 7.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000787.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000787.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000787
sculpt: sculpt.py
anchor:
  lon: -89.8006709
  lat: 31.265765
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000edd79dee3c7356c0d789cbf10a443f40a5f78daf3d7356c0369204e10a443f408db5bfb33d7356c0b7088cf50d443f401bda006c407356c01711c5e40d443f404a5e9d63407356c08df0f62004443f405d3123bc3d7356c02de8bd3104443f405d3123bc3d7356c0732cefaa07443f40edd79dee3c7356c01424b6bb07443f40edd79dee3c7356c0d789cbf10a443f40
  bbox:
  - -89.800807
  - 31.265688
  - -89.800594
  - 31.265838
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

# 95000787 — Superintendent's Home at Columbia Training School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (= candidate, materials/refinement);
`rounds/render.png` rendered for sculptor check.
Status held: stage-5 fix done, awaiting independent re-judge; footprint includes wings/gallery. Judge scores/verdict in JUDGE.md (HELD).

## Evidence

1918 Craftsman superintendent's home (Xavier Kramer), large 2-story white stuccoed masonry, gable roof broad overhanging eaves boxed cornice, 2 brick chimneys (north gable end + ridge near south gable); full-length 3-bay arcaded shed-roofed front gallery west on large square piers, end piers project above roofline; facade symmetric group of four 6/6 windows each side of central half-glass door + sidelights, repeated 2nd floor with single window+sidelights over door; south 1-story flat-roof wing, north 1-story arcaded porte-cochere, east 1-story gable kitchen wing NE. Text+Photos PDF read/viewed.

## Match decision

e1c0d523 score 90.0 point-in-footprint; outline 20.3x16.6 m includes gallery + east wing, modeled inside it. Chosen GERS `e1c0d523-bbb1-4782-8272-40fb82b6020e` v4 (Overture 2026-12-16.0,
sources ['Microsoft ML Buildings'], footprint area 282 m2). Anchor is the
footprint ring vertex-mean (-89.8006709, 31.265765),
verified: false.

## Model

Frame u 16.6 m at 90 deg, v depth 15.5 m, principal facade
at +v. Eave 7.0 m, total 10.0 m from nomination description
and photo proportion (Overture ML height not used). Palette wall [0.94, 0.92, 0.88, 1],
roof [0.44, 0.38, 0.34, 1], accent [0.34, 0.3, 0.26, 1], texture stucco.
Lettering/signage not modeled. Gaps and inference are flagged in the held
reason and match decision above; uncertainty is labeled, not smoothed.

## Stage 5 fix round

Independent judge (stage-4 gate) scored this HELD; largest discrepancy and fixes are in `JUDGE.md`. Stage 5 addresses it: depth corrected to outline (gallery + kitchen inside ~16.5 m); arcaded gallery with spandrel band and end piers projecting above roofline; symmetric facade groups (four 6/6 each side of central door + sidelights, repeated above) on main wall; south flat wing, north arcaded porte-cochere, east kitchen wing distinct; boxed cornice, brick chimneys. Regression/detail pass: window/bay rhythm kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. `candidate.gltf` == `rounds/stage-5.gltf` (hash-verified); `rounds/render.png` re-rendered. Still HELD awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — 95000787 Superintendent's Home at Columbia Training School (Marion County, Mississippi)

Judge: independent of sculptor (sculptor_agent 60ea0aee-f6e9-49e4-a44f-a7582ef0252f); did not sculpt.
Method: Sec.7/nomination text + NPS photos in nps-cache/tranche5-work (photos not digitized where noted), candidate.gltf rendered at azimuths 45/135/225/315 and compared; stage-1/2/3 regression + detail pass. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/2.5/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Front gallery is a shed slab on square piers without 3-bay arcading; facade window groups (four 6/6 each side of central door, repeated above) not legible. Model depth 24.4 m overshoots 20.3x16.6 m outline incl. gallery/wing.
footprintProblem: merged

## Fixes required
1. Arcaded gallery, end piers projecting above roofline, symmetric facade groups + sidelights.
2. South flat-roof wing, north arcaded porte-cochere, east kitchen wing distinct; broad eaves/boxed cornice, 2 brick chimneys as described.

## Regression / detail pass
Openings regular in intent; arcade detail missing. Stage tris 64/624/952, candidate=stage-3.

## Independent re-judge — stage 5

Re-judge: independent, did not sculpt/judge/fix this model. Method: SKILL-main.md rubric (massing/roof, openings/bays, features, materials/color, footprint fit); README evidence + Sec.7/nomination text and NPS photos in nps-cache (not-digitized/text-embedded noted in README), stage-5 candidate rendered at azimuths 45/135/225/315 vs stage-3 az45 for regression/detail pass; painter-sort diagonal/X artefacts and untextured render walls not penalised, materials judged from palette/texture. candidate.gltf == rounds/stage-5.gltf (hash-verified in judge sheets). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/4/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Merged footprint incl. gallery/wings caps fit; arcaded gallery with end piers above roofline, symmetric four-window facade groups, south wing, north porte-cochere and east kitchen wing now distinct, but facade groups behind gallery weakly legible.
footprintProblem: merged

Regression / detail pass: No regression: openings symmetric/regular, boxed cornice and brick chimneys as described; arcade detail evidenced.
