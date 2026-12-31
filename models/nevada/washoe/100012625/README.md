---
nrhp_ref: 100012625
name: Bethel AME Parsonage
state: nevada
county: washoe
city: Reno
address: 411 E. Seventh Street
gers_id: 624894e0-1704-42ed-b628-2cac56a64126
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.80978484166667
lat: 39.534749425
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012625.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012625.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012625
sculpt: sculpt.py
anchor:
  lon: -119.80978484166667
  lat: 39.534749425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 0103000000010000000d00000065ef7b8ad2f35dc0de8bd42071c44340ace3f8a1d2f35dc0ef80fcb671c44340880d164ed2f35dc007f1dcd671c4434041e8ead8d2f35dc094fb784375c443404cd5873fd4f35dc065bf93bb74c44340b1f9b836d4f35dc0065b368474c44340c9699956d4f35dc04d21a17774c443409972cf04d4f35dc096630d7272c443409f8ec70cd4f35dc04265b26e72c4434070c50fdfd3f35dc06d74ce4f71c443402387889bd3f35dc073a7cf6971c4434052f41b81d3f35dc0557ab7c370c4434065ef7b8ad2f35dc0de8bd42071c44340
  bbox:
  - -119.8098351
  - 39.5346913
  - -119.809711
  - 39.5348286
publishable: false
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a558ba99-df9a-4c6c-af6d-d579749e8a49
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: none
---

# 100012625 — Bethel AME Parsonage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement, judged HELD), `stage-5.gltf` (judge-fix round =
candidate, pending independent re-judge; stage 4 was the judge gate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

Substitute nomination summary (NPS PDF not digitized): 1916 1.5-story closed-gable Colonial Revival, wood frame narrow clapboard+patterned shingles, partial front porch Tuscan columns, wide shed dormer west, fixed/double-hung/casement box-frame second windows, pediment-like closed gable, blue clapboard. Text-only substitute.

## Match decision

Top 624894e0 score90 point-in area109m2 accepted; 1997 duplex behind not modelled.
Chosen GERS `624894e0-1704-42ed-b628-2cac56a64126` v2, score 90.0, dist 0.0 m,
area 109.0 m². Anchor = footprint ring vertex-mean (-119.80978484166667, 39.534749425),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -6.5..6.5 m, v -4.2..4.2 m
   at 104°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
4. Independent judge gate: HELD, mean 3.30 (scores 3/3/3/3.5/4).
5. Fix round: Text-only substitute fixes: rebuilt the west wide shed dormer as a true shed dormer (low shed roof, three box-frame windows) replacing the distorted gable dormer, pediment-like closed gable with trim gable face, pediment band/returns, patterned-shingle upper band with vertical pattern strips and shingle lap lines on the gable, and Tuscan porch column capitals.
   Candidate = stage 5, pending independent re-judge.

## Palette / heights

Wall [0.32, 0.45, 0.62, 1] (clapboard), roof [0.32, 0.3, 0.28, 1], accent [0.92, 0.9, 0.84, 1].
Eave 4.6 m, total 7.6 m (nomination/photo proportion;
Overture height 4.93655252456665).

## Gaps / judge

Stage-3 independent judge HELD (mean 3.30); stage-5 fix applied
against the judge's largest discrepancy (see JUDGE.md), pending independent
re-judge — no pass claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 100012625 Bethel AME Parsonage

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: Text-only substitute: wide shed dormer and patterned-shingle/closed-gable detail are distorted/absent.
footprintProblem: none

## Assessment
1.5-story blue-clapboard Colonial Revival, partial Tuscan-column porch and closed gable present; point-in footprint.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Rebuild west shed dormer and pediment-like closed gable, add patterned shingles.

## Stage-5 fix applied (fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927; not a re-judge)
Text-only substitute fixes: rebuilt the west wide shed dormer as a true shed dormer (low shed roof, three box-frame windows) replacing the distorted gable dormer, pediment-like closed gable with trim gable face, pediment band/returns, patterned-shingle upper band with vertical pattern strips and shingle lap lines on the gable, and Tuscan porch column capitals.
Regression/detail self-check by fix agent: stage-5 geometry compared with stage-3 (bounds/triangles recorded at package verify); openings kept regular rectangles/arches except documented diamond/triangular/Palladian details; silhouette details checked against the fix instructions above. Independent re-judge owed; verdict remains HELD until then.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3/3/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: Text-only substitute: rebuilt shed dormer breaks the roof as pale diagonal strips (regression vs stage 3's clean roof) and patterned-shingle/closed-gable detail reads weakly.
footprintProblem: none

Assessment: Blue clapboard palette, partial porch with Tuscan capitals, pediment-like closed gable with returns and three box-frame dormer windows follow the substitute summary; point-in footprint.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
