---
nrhp_ref: 02000874
name: Barnard, W.E., House
state: nevada
county: washoe
city: Reno
address: 950 Joaquin Miller Dr.
gers_id: 17630729-cb07-4ff1-ae02-757e79d3776f
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.820413555
lat: 39.512967950000004
eave_height_m: 3.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000874.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000874.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000874
sculpt: sculpt.py
anchor:
  lon: -119.820413555
  lat: 39.512967950000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 01030000000100000015000000b279c14c80f45dc0f7f4c76aa9c1434030b54a557ff45dc037b00bf5aac14340fa28232e80f45dc0d8176426acc143409a79724d81f45dc0fc0d2439aac14340d663117981f45dc0fc694881aac14340e13c410782f45dc04a213592a9c143405eb7add282f45dc038e4558ca9c143407c1574d682f45dc06ddd729aaac14340161cb9c983f45dc03221e692aac14340999eb0c483f45dc05ca6cb07a9c143402887aaf383f45dc032271e06a9c143404bea5fed83f45dc0f8e69205a7c14340edfe678382f45dc087a17a10a7c14340c37fba8182f45dc06fd575a8a6c14340f3aace6a81f45dc04051d9b0a6c1434094bc3ac780f45dc039605793a7c1434024d6e25380f45dc06f0388cca6c1434006a9caad7ff45dc033897ac1a7c143401e75cf1580f45dc068f86063a8c143401254e81780f45dc00fdb711ea9c14340b279c14c80f45dc0f7f4c76aa9c14340
  bbox:
  - -119.8205537
  - 39.5128985
  - -119.8202718
  - 39.5130661
publishable: false
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a558ba99-df9a-4c6c-af6d-d579749e8a49
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: too-big
---

# 02000874 — Barnard, W.E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement, judged HELD), `stage-5.gltf` (judge-fix round =
candidate, pending independent re-judge; stage 4 was the judge gate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

1930 Tudor/Cotswold cottage, 1,118sqft cross plan, multi-colour rough-cut stone walls, large stone beehive chimney NE front corner, high-pitched gabled entry Tudor arch SW corner, central cross gable + rear kitchen gable, no eave overhang, composition shingle, metal multi-light casements. Photo1 stone cottage, beehive chimney left, arched entry gable right.

## Match decision

Top 17630729 score31.3 dist8.7m area256m2 assumptive <=25m; footprint includes garage/merged mass, 104m2 house modelled inside, flagged.
Chosen GERS `17630729-cb07-4ff1-ae02-757e79d3776f` v3, score 31.3, dist 8.7 m,
area 255.9 m². Anchor = footprint ring vertex-mean (-119.820413555, 39.512967950000004),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -7..7 m, v -5.5..5.5 m
   at 7°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
4. Independent judge gate: HELD, mean 3.20 (scores 3.5/3/3.5/3.5/2.5).
5. Fix round: Compressed plan to the 1,118 sq ft cottage only (14x11 m to 11.2x8.8 m, entry gable pulled in), tapered/shortened the beehive chimney into stacked diminishing stone drums with a low cone cap (7.1 m silo to 5.9 m), and regularised openings as grouped narrow multi-light casements.
   Candidate = stage 5, pending independent re-judge.

## Palette / heights

Wall [0.55, 0.47, 0.38, 1] (stone), roof [0.32, 0.28, 0.24, 1], accent [0.62, 0.54, 0.44, 1].
Eave 3.2 m, total 6.4 m (nomination/photo proportion;
Overture height 5.524906635284424).

## Gaps / judge

Stage-3 independent judge HELD (mean 3.20); stage-5 fix applied
against the judge's largest discrepancy (see JUDGE.md), pending independent
re-judge — no pass claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 02000874 Barnard, W.E., House

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Beehive chimney reads as a tall silo and the cross-plan mass spreads beyond the 1,118 sq ft cottage into merged/garage footprint.
footprintProblem: too-big

## Assessment
Stone Tudor cottage, high-pitched arched entry gable, cross gables and corner chimney are present; 256 m2 footprint includes garage/merged mass.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Taper/shorten beehive chimney, compress plan to house only, add multi-light casement rhythm.

## Stage-5 fix applied (fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927; not a re-judge)
Compressed plan to the 1,118 sq ft cottage only (14x11 m to 11.2x8.8 m, entry gable pulled in), tapered/shortened the beehive chimney into stacked diminishing stone drums with a low cone cap (7.1 m silo to 5.9 m), and regularised openings as grouped narrow multi-light casements.
Regression/detail self-check by fix agent: stage-5 geometry compared with stage-3 (bounds/triangles recorded at package verify); openings kept regular rectangles/arches except documented diamond/triangular/Palladian details; silhouette details checked against the fix instructions above. Independent re-judge owed; verdict remains HELD until then.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Side/rear openings remain sparse and the 256 m2 footprint still includes garage/merged mass beyond the 1,118 sq ft cottage, capping footprint fit.
footprintProblem: too-big

Assessment: Compressed cross plan, tapered stacked-drum beehive chimney with cone cap, Tudor-arched entry gable and grouped multi-light casements now match Section 7/Photo 1; stone palette correct.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
