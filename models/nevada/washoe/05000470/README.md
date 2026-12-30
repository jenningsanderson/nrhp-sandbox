---
nrhp_ref: 1311032
name: Miller--Rowe--Holgate House
state: nevada
county: washoe
city: Reno
address: 18 Winter St.
gers_id: 982a3640-1bc7-411d-ae71-791b48cbbc21
overture_version: 3
status: finished
held_reason: null
lon: -119.8222554125
lat: 39.5220555125
eave_height_m: 6.3
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000470.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000470.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000470
sculpt: sculpt.py
anchor:
  lon: -119.8222554125
  lat: 39.5220555125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 010300000001000000090000006c89a6fda0f45dc053701d88d1c2434090be49d3a0f45dc05fa80d98d1c24340f5f983dca0f45dc07d4befd1d1c24340f6e51604a0f45dc0e2e24d23d2c24340dea34808a0f45dc02300ee68d2c24340b070372d9df45dc06a36ea7cd3c24340d32f116f9df45dc09fe74f1bd5c24340b9de3653a1f45dc0ff23d3a1d3c243406c89a6fda0f45dc053701d88d1c24340
  bbox:
  - -119.8223465
  - 39.5220194
  - -119.8220933
  - 39.5221285
publishable: true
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
footprint_problem: none
---

# 05000470 — Miller--Rowe--Holgate House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement, judged HELD), `stage-5.gltf` (judge-fix round =
candidate, pending independent re-judge; stage 4 was the judge gate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

2-story simplified Colonial Revival rectangular concrete foundation front gable, brick chimney rear, projecting 2-story bay north of front door, attached porch square posts lattice, balcony above decorative railing, paneled door 3 lights, stretcher brick veneer soldier-course arches, 4/1 2/2 3/3 sash. Photo1 brick house bay left, porch+balcony centre.

## Match decision

Top 982a3640 score90 point-in-footprint area124m2 (named Rolled Mountain Creamery, current use); accepted.
Chosen GERS `982a3640-1bc7-411d-ae71-791b48cbbc21` v3, score 90.0, dist 0.0 m,
area 124.4 m². Anchor = footprint ring vertex-mean (-119.8222554125, 39.5220555125),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -10..10 m, v -3.6..3.6 m
   at 14°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
4. Independent judge gate: HELD, mean 3.40 (scores 3/3.5/3/3.5/4).
5. Fix round: Projected the two-story bay as a polygonal (canted-side) bay with windows on front and canted faces on both floors under its own hip, clarified the front gable as a cross gable over the porch centre with trim gable/attic window over a side-gable main roof, and gave front/bay windows segmental soldier-course arches.
   Candidate = stage 5, pending independent re-judge.

## Palette / heights

Wall [0.52, 0.3, 0.22, 1] (brick), roof [0.32, 0.29, 0.27, 1], accent [0.9, 0.87, 0.8, 1].
Eave 6.3 m, total 8.8 m (nomination/photo proportion;
Overture height 4.8341450691223145).

## Gaps / judge

Stage-3 independent judge HELD (mean 3.40); stage-5 fix applied
against the judge's largest discrepancy (see JUDGE.md), pending independent
re-judge — no pass claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 05000470 Miller--Rowe--Holgate House

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3.5/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: Projecting two-story bay north of door does not read as a bay; front-gable/hip roof junction is ambiguous.
footprintProblem: none

## Assessment
Two-story brick Colonial Revival, porch with balcony above, regular sash and rear chimney present; point-in footprint.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Project/polygon the bay, clarify front gable and soldier-course window arches.

## Stage-5 fix applied (fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927; not a re-judge)
Projected the two-story bay as a polygonal (canted-side) bay with windows on front and canted faces on both floors under its own hip, clarified the front gable as a cross gable over the porch centre with trim gable/attic window over a side-gable main roof, and gave front/bay windows segmental soldier-course arches.
Regression/detail self-check by fix agent: stage-5 geometry compared with stage-3 (bounds/triangles recorded at package verify); openings kept regular rectangles/arches except documented diamond/triangular/Palladian details; silhouette details checked against the fix instructions above. Independent re-judge owed; verdict remains HELD until then.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: Porch/balcony read small against the photo, rear brick chimney is a pale slab, and side elevations are sparse.
footprintProblem: none

Assessment: Projecting two-story polygonal bay with canted-face windows, clarified front cross gable, segmental soldier-course arches and stretcher-brick palette match Section 7/Photo 1; point-in footprint.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
