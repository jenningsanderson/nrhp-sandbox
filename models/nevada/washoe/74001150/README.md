---
nrhp_ref: 74001150
name: Old Winters Ranch/Winters Mansion
state: nevada
county: washoe
city: Carson City
address: N of Carson City
gers_id: 6552efda-cb96-4058-a86c-e335c90ff856
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.82269252500001
lat: 39.311762
eave_height_m: 8.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001150.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001150.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001150
sculpt: sculpt.py
anchor:
  lon: -119.82269252500001
  lat: 39.311762
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 010300000001000000050000003af0c572a6f45dc0c172840ce4a74340053f60d4a4f45dc08e1ebfb7e9a743409e84888aa7f45dc0f3afe595eba7434009d68228a9f45dc02504abeae5a743403af0c572a6f45dc0c172840ce4a74340
  bbox:
  - -119.8228246
  - 39.311647
  - -119.8225604
  - 39.311877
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
  sculptor_agent: a558ba99-df9a-4c6c-af6d-d579749e8a49
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74001150 — Old Winters Ranch/Winters Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement = candidate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

Winters Mansion 3-story Carpenter Gothic 18 rooms light green dark red trim, Gothic windows, 15ft window east+west, three windows north+south, full veranda turned posts scrollwork, brick ground floor stucco off-white, ground porch. Photo1 steep gable tall Gothic window, full veranda.

## Match decision

Top 6552efda score90 point-in area328m2 21x15.6 accepted.
Chosen GERS `6552efda-cb96-4058-a86c-e335c90ff856` v2, score 90.0, dist 0.0 m,
area 328.2 m². Anchor = footprint ring vertex-mean (-119.82269252500001, 39.311762),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -10.5..10.5 m, v -7.8..7.8 m
   at 66°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
   Candidate = stage 3.

## Palette / heights

Wall [0.72, 0.78, 0.68, 1] (clapboard), roof [0.34, 0.3, 0.27, 1], accent [0.48, 0.2, 0.18, 1].
Eave 8.2 m, total 12.4 m (nomination/photo proportion;
Overture height 6.747936725616455).

## Gaps / judge

Held pending independent judge; same-agent render self-check only, no
independent scores claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58)

Judge scores (stage-3, massing/openings/features/materials/footprint): 3/3/3/3.5/3.5 = 3.20 HELD. Largest discrepancy: Cross-gable front/tall Gothic window lost in barn-like block; veranda scrollwork weak.
Fix: Front cross gable with 15ft Gothic window, wrap veranda turned posts/scroll brackets/rails all sides.
Regression check vs stage-3 in JUDGE.md. Candidate = rounds/stage-5.gltf; verdict stays HELD pending independent re-judge (fix agent did not re-judge own fix).

## Judge reviews

# Judge review — 74001150 Old Winters Ranch/Winters Mansion

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Cross-gable front with tall Gothic window is lost in a long barn-like gable block; three-story/veranda scrollwork weak.
footprintProblem: none

## Assessment
Steep gable, full veranda, Gothic windows and light-green/dark-red palette present; point-in footprint.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Restore front cross gable/15 ft Gothic window, turned veranda posts and story heights.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58; not a re-judge)

Applied: Front cross gable with 15ft Gothic window, wrap veranda turned posts/scroll brackets/rails all sides.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm (no irregular/overlapping additions); silhouette features checked against Section 7 (tower/spire/dormer/porch forms as documented, no statue/spire confusion); generic undocumented detail removed where noted; massing shrunk/recomposed inside footprint where judge flagged too-big/wrong-shape. Candidate = rounds/stage-5.gltf, package rebuilt. Verdict remains HELD pending independent re-judge.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: 15 ft Gothic front window and turned-post/scrollwork veranda still read weakly, and three-story height is compressed into a long two-story block.
footprintProblem: none

Assessment: Front cross gable, wrap veranda with posts/scroll brackets/rails on all sides, Gothic windows and light-green/dark-red palette match Section 7/Photo 1; point-in footprint.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
