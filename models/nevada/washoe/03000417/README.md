---
nrhp_ref: 786703
name: Patrick Ranch House
state: nevada
county: washoe
city: Reno
address: 1225 Gordon Ave.
gers_id: 89fdb853-53dc-4efc-bb28-51a89b790075
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.81859285
lat: 39.51214035
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000417.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000417.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000417
sculpt: sculpt.py
anchor:
  lon: -119.81859285
  lat: 39.51214035
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 01030000000100000005000000c8ae59d361f45dc0c9cc052e8fc14340c6cd5fd765f45dc05254ec1e8fc14340de0f2ed365f45dc07d6940738cc14340e0f027cf61f45dc0f4e159828cc14340c8ae59d361f45dc0c9cc052e8fc14340
  bbox:
  - -119.8187159
  - 39.5120987
  - -119.8184698
  - 39.512182
publishable: false
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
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
footprint_problem: wrong-shape
---

# 03000417 — Patrick Ranch House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement, judged HELD), `stage-5.gltf` (judge-fix round =
candidate, pending independent re-judge; stage 4 was the judge gate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

c.1901 Folk Victorian/Queen Anne 2-story, stone foundation, 3-wrap porch NE with stone railing wall, second-story balcony square columns wood railing, 8:12 roof boxed eaves frieze, horizontal v-groove siding, tall 1/1 sash, two-story sloping bay north, offset front door. Photo1 two-story house, full porch+balcony, front gable.

## Match decision

Top 89fdb853 score34.9 dist5.1m area191m2 ML rectangle 21.1x9.0, score>=34; porch/bay modelled inside rectangle.
Chosen GERS `89fdb853-53dc-4efc-bb28-51a89b790075` v4, score 34.9, dist 5.1 m,
area 190.9 m². Anchor = footprint ring vertex-mean (-119.81859285, 39.51214035),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -10.5..10.5 m, v -4.5..4.5 m
   at 1°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
4. Independent judge gate: HELD, mean 2.90 (scores 2.5/3/3/3/3).
5. Fix round: Rebuilt roof as a side-gable main roof with a clear front cross gable (attic window, trim gable), replaced the rectangular bay end with a two-story polygonal sloping bay with windows on front and canted faces under its own hip, and broke the porch/balcony slabs into columned bays: segmented stone porch railing with entry gap, balcony frieze, denser square columns, wood rail and a hipped porch roof.
   Candidate = stage 5, pending independent re-judge.

## Palette / heights

Wall [0.42, 0.36, 0.3, 1] (clapboard), roof [0.3, 0.27, 0.25, 1], accent [0.9, 0.88, 0.82, 1].
Eave 6.2 m, total 9.0 m (nomination/photo proportion;
Overture height 4.408864498138428).

## Gaps / judge

Stage-3 independent judge HELD (mean 2.90); stage-5 fix applied
against the judge's largest discrepancy (see JUDGE.md), pending independent
re-judge — no pass claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 03000417 Patrick Ranch House

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2.5/3/3/3/3 = 2.90
Verdict: HELD
Largest discrepancy: Front gable is lost in a distorted hip-like roof; two-story sloping bay absent and balcony/porch read as long slabs.
footprintProblem: wrong-shape

## Assessment
Two-story Folk Victorian mass, wrap porch/balcony and tall sash present, but ML rectangle footprint forces porch/bay inside a plain rectangle.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Rebuild front cross gable and sloping bay, break porch/balcony into columned bays with railing.

## Stage-5 fix applied (fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927; not a re-judge)
Rebuilt roof as a side-gable main roof with a clear front cross gable (attic window, trim gable), replaced the rectangular bay end with a two-story polygonal sloping bay with windows on front and canted faces under its own hip, and broke the porch/balcony slabs into columned bays: segmented stone porch railing with entry gap, balcony frieze, denser square columns, wood rail and a hipped porch roof.
Regression/detail self-check by fix agent: stage-5 geometry compared with stage-3 (bounds/triangles recorded at package verify); openings kept regular rectangles/arches except documented diamond/triangular/Palladian details; silhouette details checked against the fix instructions above. Independent re-judge owed; verdict remains HELD until then.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/3.5/3.5/3/3 = 3.30
Verdict: HELD
Largest discrepancy: Front cross gable reads as a small dormer on a long barn-like block inside the 21.1x9.0 m ML rectangle; porch/balcony still slab-like and wall colour is muddy against the photo.
footprintProblem: wrong-shape

Assessment: Side-gable main roof, two-story polygonal sloping bay, columned porch with segmented stone railing and balcony rail/frieze are present and regular; tall sash rhythm matches Section 7/Photo 1.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
