---
nrhp_ref: '100003951'
name: Carrollton Community House
state: mississippi
county: carroll
city: Carrollton
address: 305 Lexington St.
gers_id: 212dc0f6-117d-46aa-afc8-42a952fd79fe
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.9203358
lat: 33.5039082
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003951.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003951.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003951
sculpt: sculpt.py
anchor:
  lon: -89.9203358
  lat: 33.5039082
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000488c9e5be87a56c0a128756e7fc040404d49d6e1e87a56c02cbccb457cc04040fc3fe2b2e57a56c020b825cd7ac040409133034be47a56c0043e9a4583c040403153a40ce67a56c09f16cd1484c040401fa0fb72e67a56c0b84a66ab81c0404013375d05e77a56c0cfe858ef81c04040bfd94180e77a56c0489bf4087fc04040488c9e5be87a56c0a128756e7fc04040
  bbox:
  - -89.920464
  - 33.5037476
  - -89.9201839
  - 33.5040308
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 60ea0aee-f6e9-49e4-a44f-a7582ef0252f
  judge_agent: 971fcd15-1400-4d33-8ab3-f410b13b5b2a
  fix_agent: 1a78643c-29fe-4844-896e-a7d66cc4d6eb
  rejudge_agent: 31b52b17-f9a3-48c0-95a6-f7add1207046
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100003951 — Carrollton Community House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (= candidate, materials/refinement);
`rounds/render.png` rendered for sculptor check.
Status held: stage-5 fix done, awaiting independent re-judge; photos embedded in Text PDF only. Judge scores/verdict in JUDGE.md (HELD).

## Evidence

1935-36 WPA Rustic log community house, 1-story stacked peeled round pine logs saddle-notched with cement chinking, brick piers, hipped asphalt roof, massive stacked-stone exterior chimneys at each end; front east, centered recessed entrance under hipped porch roof on round wood posts, double wood doors; north-end meeting-room wing, west rear kitchen/bath projection, 6/6 windows; floor plan long N-S ball room + meeting room north + kitchen SW. Photos PDF not digitized; photos embedded in Text PDF viewed.

## Match decision

212dc0f6 score 120.0 point-in-footprint + polygon overlap; outline 26.0x31.3 m rotated ~16 deg, long axis N-S as plan. Chosen GERS `212dc0f6-117d-46aa-afc8-42a952fd79fe` v4 (Overture 2026-12-16.0,
sources ['Microsoft ML Buildings'], footprint area 433 m2). Anchor is the
footprint ring vertex-mean (-89.9203358, 33.5039082),
verified: true.

## Model

Frame u 29 m at -106 deg, v depth 15 m, principal facade
at +v. Eave 3.6 m, total 6.2 m from nomination description
and photo proportion (Overture ML height not used). Palette wall [0.38, 0.28, 0.2, 1],
roof [0.42, 0.33, 0.26, 1], accent [0.8, 0.76, 0.68, 1], texture log.
Lettering/signage not modeled. Gaps and inference are flagged in the held
reason and match decision above; uncertainty is labeled, not smoothed.

## Stage 5 fix round

Independent judge (stage-4 gate) scored this HELD; largest discrepancy and fixes are in `JUDGE.md`. Stage 5 addresses it: hip roof lowered/tightened to log walls; stacked-stone chimneys integral to ends, tapered, shorter; chinking bands + saddle-notched corners; recessed porch; north meeting wing and west kitchen projection distinct; openings darkened. Regression/detail pass: window/bay rhythm kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. `candidate.gltf` == `rounds/stage-5.gltf` (hash-verified); `rounds/render.png` re-rendered. Still HELD awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — 100003951 Carrollton Community House (Carroll County, Mississippi)

Judge: independent of sculptor (sculptor_agent 60ea0aee-f6e9-49e4-a44f-a7582ef0252f); did not sculpt.
Method: Sec.7/nomination text + NPS photos in nps-cache/tranche5-work (photos not digitized where noted), candidate.gltf rendered at azimuths 45/135/225/315 and compared; stage-1/2/3 regression + detail pass. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/3.5 = 3.10
Verdict: HELD
Largest discrepancy: Hipped roof is an oversized flat slab overhanging the log walls and end chimneys are tall cream pillars detached in reading; photo shows lower hipped roof, massive stacked-stone chimneys integral to ends, log walls dominant.
footprintProblem: none

## Fixes required
1. Lower/tighten hip roof to walls; integrate stone chimneys at ends with correct taper/material.
2. Show saddle-notched log corners/chinking, recessed centered porch, north meeting wing and west kitchen projection distinctly.

## Regression / detail pass
6/6 window rhythm plausible, no irregular regression. Footprint fit good (point-in, outline matches plan). Stage tris 26/314/680, candidate=stage-3.

## Independent re-judge — stage 5

Re-judge: independent, did not sculpt/judge/fix this model. Method: SKILL-main.md rubric (massing/roof, openings/bays, features, materials/color, footprint fit); README evidence + Sec.7/nomination text and NPS photos in nps-cache (not-digitized/text-embedded noted in README), stage-5 candidate rendered at azimuths 45/135/225/315 vs stage-3 az45 for regression/detail pass; painter-sort diagonal/X artefacts and untextured render walls not penalised, materials judged from palette/texture. candidate.gltf == rounds/stage-5.gltf (hash-verified in judge sheets). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Hipped roof still dominates as a broad slab over the log walls and end chimneys read cream rather than massive stacked stone, though roof is lowered/tightened, chinking/saddle-notch bands and recessed porch added, wings distinct.
footprintProblem: none

Regression / detail pass: No regression: 6/6 rhythm plausible, footprint fit good; added log/chinking complexity is evidenced.
