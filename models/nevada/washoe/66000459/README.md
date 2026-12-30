---
nrhp_ref: 66000459
name: Newlands, Senator Francis G., House
state: nevada
county: washoe
city: Reno
address: 17 Elm Ct.
gers_id: 77ab5350-903a-4654-9d48-f1ec699ea79e
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.82061089545455
lat: 39.52147023181818
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000459.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000459.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000459
sculpt: sculpt.py
anchor:
  lon: -119.82061089545455
  lat: 39.52147023181818
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 01030000000100000017000000732cefaa87f45dc07d11233abac24340aa79330f85f45dc099d6a6b1bdc24340b60d486785f45dc0e6875b4fbec2434057957d5784f45dc07a13e8b8bfc2434081a1fdfe83f45dc02d62331bbfc24340bdea5cac83f45dc0576b1789bfc24340586da3a682f45dc0ecd401b5bdc24340e7a0f07e81f45dc098d06e3ebfc24340ff27dab081f45dc039245a97bfc2434082c1dabd81f45dc07a6f0c01c0c2434052f5865682f45dc002678412c1c24340cfb7aa9182f45dc0cdafe600c1c2434087646df882f45dc020949cb8c1c243406f08fab083f45dc05c0eaac3c0c24340d454055985f45dc08453d5bac3c243409e9acb0d86f45dc0a88b14cac2c24340af61e17f86f45dc08425c396c3c24340551344dd87f45dc0024ddfc6c1c243404a54b99a86f45dc0036dbc85bfc243408ade4ec788f45dc03a5edca1bcc243402b63e87d88f45dc0889fff1ebcc2434002124da088f45dc08e76dcf0bbc24340732cefaa87f45dc07d11233abac24340
  bbox:
  - -119.8208483
  - 39.5213082
  - -119.8204038
  - 39.5215982
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a558ba99-df9a-4c6c-af6d-d579749e8a49
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 66000459 — Newlands, Senator Francis G., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement = candidate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

1890 Shingle Style 2.5-story large rectangular gable roof, single-story library wing southeast, redwood shingles/cedar shake later asbestos shingle. Photo1 gabled shingle house among trees, chimney. NHL.

## Match decision

Top 77ab5350 score120 point-in+overlap area493m2 name Francis G. Newlands Home; footprint includes wings/merged, main+library wing modelled inside.
Chosen GERS `77ab5350-903a-4654-9d48-f1ec699ea79e` v3, score 120.0, dist 0.0 m,
area 492.7 m². Anchor = footprint ring vertex-mean (-119.82061089545455, 39.52147023181818),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -13..13 m, v -9..9 m
   at 20°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
   Candidate = stage 3.

## Palette / heights

Wall [0.62, 0.55, 0.46, 1] (clapboard), roof [0.42, 0.36, 0.3, 1], accent [0.85, 0.8, 0.7, 1].
Eave 7.0 m, total 10.4 m (nomination/photo proportion;
Overture height 6.079853057861328).

## Gaps / judge

Held pending independent judge; same-agent render self-check only, no
independent scores claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58)

Judge scores (stage-3, massing/openings/features/materials/footprint): 2.5/3/2.5/3/3 = 2.80 HELD. Largest discrepancy: Roof gambrel/barn-like; library wing/front gable weak, porch over-extended.
Fix: Steep Shingle gable main 18x12 + front cross gable, separate SE 1-story library wing, short porch, redwood-shingle palette/dark glass.
Regression check vs stage-3 in JUDGE.md. Candidate = rounds/stage-5.gltf; verdict stays HELD pending independent re-judge (fix agent did not re-judge own fix).

## Judge reviews

# Judge review — 66000459 Newlands, Senator Francis G., House

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2.5/3/2.5/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Roof reads gambrel/barn-like rather than large Shingle Style gable; library wing and front gable composition weak, porch over-extended.
footprintProblem: too-big

## Assessment
2.5-story shingled house mass present, but 493 m2 footprint includes wings/merged mass and model fills it as a long block.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Rebuild steep gable roof/front composition, separate southeast library wing, use redwood-shingle palette.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58; not a re-judge)

Applied: Steep Shingle gable main 18x12 + front cross gable, separate SE 1-story library wing, short porch, redwood-shingle palette/dark glass.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm (no irregular/overlapping additions); silhouette features checked against Section 7 (tower/spire/dormer/porch forms as documented, no statue/spire confusion); generic undocumented detail removed where noted; massing shrunk/recomposed inside footprint where judge flagged too-big/wrong-shape. Candidate = rounds/stage-5.gltf, package rebuilt. Verdict remains HELD pending independent re-judge.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Openings remain sparse, short porch reads weakly, and the 493 m2 footprint includes wings/merged mass beyond the main house and library wing.
footprintProblem: too-big

Assessment: Steep Shingle Style gable with front cross gable, separate SE 1-story library wing and redwood-shingle/dark-glass palette match Section 7/Photo 1 better than the stage-3 gambrel/barn reading.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
