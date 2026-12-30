---
nrhp_ref: 02000875
name: Greystone Castle
state: nevada
county: washoe
city: Reno
address: 970 Joaquin Miller Dr.
gers_id: d8f41a61-d014-4f1d-8c2f-8dfa33b2d5a6
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.82067480666666
lat: 39.513024019999996
eave_height_m: 3.3
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000875.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000875.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000875
sculpt: sculpt.py
anchor:
  lon: -119.82067480666666
  lat: 39.513024019999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 0103000000010000001000000021aa95ae85f45dc07fd29a30abc14340803c050a86f45dc05553ed2eabc1434015fcdb0a86f45dc0e34f5436acc14340b5c2f4bd86f45dc0bad0a634acc1434020031ebd86f45dc06d95bb2aabc143404438c19286f45dc08bc80b44aac14340c7ffd3c386f45dc08bc80b44aac14340fd9f68c386f45dc0afb893e3a9c143403e33d29c86f45dc0afb893e3a9c14340a973fb9b86f45dc0b07614e7a8c14340b69db64684f45dc0c1b3f3eca8c1434075dc3a4984f45dc0370c303dabc14340c2d20a1d85f45dc079cdab3aabc14340c2d20a1d85f45dc04faa2281abc14340eb0901af85f45dc0252b757fabc1434021aa95ae85f45dc07fd29a30abc14340
  bbox:
  - -119.8207254
  - 39.512967
  - -119.8205735
  - 39.513068
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a558ba99-df9a-4c6c-af6d-d579749e8a49
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: none
---

# 02000875 — Greystone Castle

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement, judged HELD), `stage-5.gltf` (judge-fix round =
candidate, pending independent re-judge; stage 4 was the judge gate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

1930 Greystone Castle, 1,220sqft, cross gable single dominant front gable, medium pitch flared eaves no overhang, wood shake, rough-cut stone walls, lapped boards gable ends except stone front, tapering stone chimney east wall, large multi-pane Gothic front window, metal casements. Photo1 stone cottage big arched window left.

## Match decision

Top d8f41a61 score32.4 dist7.6m area113m2 assumptive <=25m; area matches 1,220sqft=113m2 exactly.
Chosen GERS `d8f41a61-d014-4f1d-8c2f-8dfa33b2d5a6` v3, score 32.4, dist 7.6 m,
area 112.6 m². Anchor = footprint ring vertex-mean (-119.82067480666666, 39.513024019999996),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -6.5..6.5 m, v -5.5..5.5 m
   at 5°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
4. Independent judge gate: HELD, mean 3.40 (scores 3.5/3/3/3.5/4).
5. Fix round: Added flared eave skirts at the wall line on main and front-gable roofs, lapped-board gable ends (board material plus horizontal lap lines on both end gables; stone front gable kept stone), stepped taper on the east chimney, and grouped narrow metal casements on front/back/ends so openings no longer read sparse.
   Candidate = stage 5, pending independent re-judge.

## Palette / heights

Wall [0.56, 0.48, 0.39, 1] (stone), roof [0.4, 0.32, 0.24, 1], accent [0.66, 0.57, 0.46, 1].
Eave 3.3 m, total 6.6 m (nomination/photo proportion;
Overture height 6.078555107116699).

## Gaps / judge

Stage-3 independent judge HELD (mean 3.40); stage-5 fix applied
against the judge's largest discrepancy (see JUDGE.md), pending independent
re-judge — no pass claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 02000875 Greystone Castle

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: Flared eaves and lapped-board gable ends absent; openings sparse beyond the large Gothic front window.
footprintProblem: none

## Assessment
Dominant front gable, cross gable, stone walls, shake roof and tapering east chimney present; 113 m2 footprint matches 1,220 sq ft exactly.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Add flared eaves, board gable ends and metal casement pattern.

## Stage-5 fix applied (fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927; not a re-judge)
Added flared eave skirts at the wall line on main and front-gable roofs, lapped-board gable ends (board material plus horizontal lap lines on both end gables; stone front gable kept stone), stepped taper on the east chimney, and grouped narrow metal casements on front/back/ends so openings no longer read sparse.
Regression/detail self-check by fix agent: stage-5 geometry compared with stage-3 (bounds/triangles recorded at package verify); openings kept regular rectangles/arches except documented diamond/triangular/Palladian details; silhouette details checked against the fix instructions above. Independent re-judge owed; verdict remains HELD until then.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 2.5/3.5/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: Regression: the added flared-eave skirt breaks the roof plane as a pale striped hole beside the chimney, worse than stage 3's clean roof; lapped-board gable ends barely read.
footprintProblem: none

Assessment: Grouped metal casements, stepped-taper east chimney, large Gothic front window and stone/shake palette match Section 7/Photo 1, and the 113 m2 footprint matches the stated 1,220 sq ft.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
