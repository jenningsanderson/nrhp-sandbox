---
nrhp_ref: 1835531
name: Bank of Sparks
state: nevada
county: washoe
city: Sparks
address: 948 Victorian Ave.
gers_id: a3f3bd9c-daf8-44c3-a594-9544a1485e1a
overture_version: 2
status: finished
held_reason: null
lon: -119.75531822857144
lat: 39.535121971428566
eave_height_m: 5.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001013.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001013.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001013
sculpt: sculpt.py
anchor:
  lon: -119.75531822857144
  lat: 39.535121971428566
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 010300000001000000080000009835b1c057f05dc00b1baf8a81c4434015b3b9c557f05dc03effe2be7ac44340df1225c657f05dc08008162c7ac443405dad6e5056f05dc0c1c991297ac44340c8ed974f56f05dc0b577fccd7ac443409852f24556f05dc0f1f44a5986c44340443756bd57f05dc044f3a55c86c443409835b1c057f05dc00b1baf8a81c44340
  bbox:
  - -119.7553573
  - 39.5349781
  - -119.7552657
  - 39.5353504
publishable: true
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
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

# 07001013 — Bank of Sparks

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement, judged HELD), `stage-5.gltf` (judge-fix round =
candidate, pending independent re-judge; stage 4 was the judge gate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

Bank of Sparks Romanesque Revival 1-story linear N-S facing Victorian Ave: red brick+rusticated gray stone quoins, large stone elliptical arch south display window, flat roof stone cornice/parapet scroll corner stones, arched west entrance deep, recessed 1/1 windows; 1955 rear contributing building west storefront canted entry, display windows, stucco cornice awning, multi-panel metal wall pink/green. Photos PDF not digitized: text-only.

## Match decision

Top a3f3bd9c score38.4 dist1.6m area317m2 41x8m score>=34; footprint includes bank+1955 rear building, both modelled.
Chosen GERS `a3f3bd9c-daf8-44c3-a594-9544a1485e1a` v2, score 38.4, dist 1.6 m,
area 317.3 m². Anchor = footprint ring vertex-mean (-119.75531822857144, 39.535121971428566),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -20..20 m, v -3.8..3.8 m
   at 90°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
4. Independent judge gate: HELD, mean 3.10 (scores 3.5/3/2.5/2.5/4).
5. Fix round: Text-only fixes: alternating rusticated stone quoin blocks at bank corners, dentil brackets and stone parapet cornice with scroll corners, recessed arched sash with stone lintels/sills, and a distinct 1955 storefront (green metal band/panels, pink panel piers, canted entry wedge with door, larger divided display windows, stucco cornice and awning).
   Candidate = stage 5, pending independent re-judge.

## Palette / heights

Wall [0.5, 0.26, 0.2, 1] (brick), roof [0.35, 0.33, 0.31, 1], accent [0.62, 0.58, 0.52, 1].
Eave 5.4 m, total 6.2 m (nomination/photo proportion;
Overture height None).

## Gaps / judge

Stage-3 independent judge HELD (mean 3.10); stage-5 fix applied
against the judge's largest discrepancy (see JUDGE.md), pending independent
re-judge — no pass claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 07001013 Bank of Sparks

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/2.5/2.5/4 = 3.10
Verdict: HELD
Largest discrepancy: Text-only: rusticated stone quoins/cornice and 1955 pink/green metal storefront absent; openings sparse.
footprintProblem: none

## Assessment
Linear one-story flat-roof bank plus rear building, elliptical-arch south window, arched entry and awning present; footprint includes both.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Add stone quoins/parapet cornice, recessed sash rhythm and distinct 1955 storefront materials.

## Stage-5 fix applied (fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927; not a re-judge)
Text-only fixes: alternating rusticated stone quoin blocks at bank corners, dentil brackets and stone parapet cornice with scroll corners, recessed arched sash with stone lintels/sills, and a distinct 1955 storefront (green metal band/panels, pink panel piers, canted entry wedge with door, larger divided display windows, stucco cornice and awning).
Regression/detail self-check by fix agent: stage-5 geometry compared with stage-3 (bounds/triangles recorded at package verify); openings kept regular rectangles/arches except documented diamond/triangular/Palladian details; silhouette details checked against the fix instructions above. Independent re-judge owed; verdict remains HELD until then.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: Text-only: openings remain sparse on the long bank elevation and the 1955 pink/green metal storefront reads only as a green awning band at one end.
footprintProblem: none

Assessment: Rusticated quoins, dentil/stone parapet cornice with scroll corners, elliptical-arch display window, recessed arched sash and distinct 1955 canted-entry storefront follow Section 7; footprint includes both buildings as documented.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
