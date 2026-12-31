---
nrhp_ref: 76001143
name: Bowers Mansion
state: nevada
county: washoe
city: Reno
address: 19 mi. S of Reno off U.S. 395
gers_id: 565a4d4a-3474-4f82-9582-1fbf4fb870b7
overture_version: 1
status: finished
held_reason: null
lon: -119.84141583636364
lat: 39.28455067272727
eave_height_m: 7.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001143.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001143.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001143
sculpt: sculpt.py
anchor:
  lon: -119.84141583636364
  lat: 39.28455067272727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 0103000000010000000c000000f754f3c1d7f55dc0ee714b5068a44340e5ec9dd1d6f55dc0bcc161b36da443408bb26d07d9f55dc0d94a9ea16ea44340386ff7cdd8f55dc0f116a3096fa4434036ab3e57dbf55dc0790e1b1b70a44340d1f93abadbf55dc02d639ef06da443407f77e1bdd9f55dc0c23c1a3d6da443405599733adaf55dc0ac62e06f6aa44340c5347804dcf55dc06482d0306ba443409b11ef4adcf55dc094de927769a44340094db791d7f55dc0a7c585a867a44340f754f3c1d7f55dc0ee714b5068a44340
  bbox:
  - -119.8415706
  - 39.2844134
  - -119.8412365
  - 39.2846712
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: a558ba99-df9a-4c6c-af6d-d579749e8a49
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001143 — Bowers Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement = candidate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

Bowers Mansion U-shaped Georgian/Italianate, veranda three sides cupola, flat roof bracketed projecting eaves turned balusters quoins, granite+sandstone, eastern 2-story core dog-leg to 1-story els jut 8ft, south el >20ft wide dining/kitchen, north el 24ft storage/library, els ~44ft, west courtyard. Photo1 2-story mansion veranda cupola.

## Match decision

Top 565a4d4a score62.4 dist1.8m area446m2 name Bower's Mansion accepted; U plan modelled inside footprint.
Chosen GERS `565a4d4a-3474-4f82-9582-1fbf4fb870b7` v1, score 62.4, dist 1.8 m,
area 445.9 m². Anchor = footprint ring vertex-mean (-119.84141583636364, 39.28455067272727),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -13..13 m, v -11..11 m
   at -14°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
   Candidate = stage 3.

## Palette / heights

Wall [0.76, 0.7, 0.6, 1] (ashlar), roof [0.4, 0.37, 0.34, 1], accent [0.88, 0.84, 0.76, 1].
Eave 7.2 m, total 9.0 m (nomination/photo proportion;
Overture height 6.0).

## Gaps / judge

Held pending independent judge; same-agent render self-check only, no
independent scores claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58)

Judge scores (stage-3, massing/openings/features/materials/footprint): 3.5/3/3/3.5/4 = 3.40 HELD. Largest discrepancy: Els huge blank slabs; quoins/balusters/core-vs-el distinction weak.
Fix: Els windowed all elevations, quoins all corners, dense baluster rails 3 sides, core floor band vs 1-story els, cupola openings.
Regression check vs stage-3 in JUDGE.md. Candidate = rounds/stage-5.gltf; verdict stays HELD pending independent re-judge (fix agent did not re-judge own fix).

## Judge reviews

# Judge review — 76001143 Bowers Mansion

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: Els are huge blank slabs; quoins, turned balusters and two-story core/veranda distinction weak.
footprintProblem: none

## Assessment
U-shaped mansion with cupola, flat bracketed roof, three-side veranda and dog-leg els present on named footprint.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Reduce/detail els, add quoins/balusters and clarify core vs el heights.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58; not a re-judge)

Applied: Els windowed all elevations, quoins all corners, dense baluster rails 3 sides, core floor band vs 1-story els, cupola openings.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm (no irregular/overlapping additions); silhouette features checked against Section 7 (tower/spire/dormer/porch forms as documented, no statue/spire confusion); generic undocumented detail removed where noted; massing shrunk/recomposed inside footprint where judge flagged too-big/wrong-shape. Candidate = rounds/stage-5.gltf, package rebuilt. Verdict remains HELD pending independent re-judge.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: Els remain comparatively blank slabs and quoins/turned balusters read weakly at render scale against the granite/sandstone evidence.
footprintProblem: none

Assessment: U plan with 2-story core vs 1-story els, windowed els on all elevations, quoins, dense baluster rails on three sides, cupola with openings and veranda match Section 7/Photo 1; name-matched footprint.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
