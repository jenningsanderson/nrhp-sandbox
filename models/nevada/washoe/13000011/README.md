---
nrhp_ref: 13000011
name: Washoe County Library
state: nevada
county: washoe
city: Reno
address: 301 S. Center St.
gers_id: 87a49e4a-2c9a-44d6-9e04-bbbb695de8fc
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.810492
lat: 39.522498025
eave_height_m: 9.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000011.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000011.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000011
sculpt: sculpt.py
anchor:
  lon: -119.810492
  lat: 39.522498025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 0103000000010000000900000075e44867e0f35dc05ea516a5dfc24340f30b6597def35dc038fcc973d8c243406880666bd8f35dc09be3dc26dcc24340ef265360dcf35dc034cd85dbebc2434080ce4994e2f35dc054686a23e8c24340a5f21bcbe0f35dc0c8b1f50ce1c2434010786000e1f35dc0b14115ede0c24340e68585a4e0f35dc0c9b72d80dfc2434075e44867e0f35dc05ea516a5dfc24340
  bbox:
  - -119.8107043
  - 39.5222306
  - -119.8100842
  - 39.5228228
publishable: false
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a558ba99-df9a-4c6c-af6d-d579749e8a49
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: unsure-match
---

# 13000011 — Washoe County Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement, judged HELD), `stage-5.gltf` (judge-fix round =
candidate, pending independent re-judge; stage 4 was the judge gate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

1965 Downtown Library Contemporary: square brick flat roof slight overhang, 2 stories street, dark brown brick, facade NE three vertical segments middle recessed, angled/zigzag glass entry tall panels copper geometric panels above, clerestory below roofline otherwise windowless exterior, interior atrium/bridge not modelled. Photos PDF not digitized: text-only.

## Match decision

REASSIGNED: top 7c5630a4 Pioneer Center rejected (that is 04001528); chosen 87a49e4a exact name Washoe County Library score25 name-sim1.00 area1997m2, NRHP point apparently at Pioneer, flagged.
Chosen GERS `87a49e4a-2c9a-44d6-9e04-bbbb695de8fc` v3, score 25.0, dist 199.2 m,
area 1996.7 m². Anchor = footprint ring vertex-mean (-119.810492, 39.522498025),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -28..28 m, v -17..17 m
   at 111°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
4. Independent judge gate: HELD, mean 2.70 (scores 3/2/2/3/3.5).
5. Fix round: Text-only fixes: NE facade rebuilt as three vertical segments with protruding brick side segments and a genuinely recessed middle, zigzag angled glass entry as a faceted prism with copper geometric panel prism above (panel divisions, glass/copper palette separated), continuous clerestory band with mullions below the roofline on all faces, and segment joint strips; windowless brick exterior otherwise kept.
   Candidate = stage 5, pending independent re-judge.

## Palette / heights

Wall [0.38, 0.26, 0.2, 1] (brick), roof [0.42, 0.4, 0.38, 1], accent [0.62, 0.42, 0.24, 1].
Eave 9.6 m, total 10.6 m (nomination/photo proportion;
Overture height 5.472865104675293).

## Gaps / judge

Stage-3 independent judge HELD (mean 2.70); stage-5 fix applied
against the judge's largest discrepancy (see JUDGE.md), pending independent
re-judge — no pass claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 13000011 Washoe County Library

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/2/2/3/3.5 = 2.70
Verdict: HELD
Largest discrepancy: Text-only: blank slab loses zigzag glass entry, copper geometric panels, NE facade segments and clerestory.
footprintProblem: unsure-match

## Assessment
Square flat-roof brick library mass on reassigned exact-name footprint, but identity features are largely missing and NRHP point was at Pioneer.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Model recessed middle segment, angled glass entry, copper panels and clerestory band.

## Stage-5 fix applied (fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927; not a re-judge)
Text-only fixes: NE facade rebuilt as three vertical segments with protruding brick side segments and a genuinely recessed middle, zigzag angled glass entry as a faceted prism with copper geometric panel prism above (panel divisions, glass/copper palette separated), continuous clerestory band with mullions below the roofline on all faces, and segment joint strips; windowless brick exterior otherwise kept.
Regression/detail self-check by fix agent: stage-5 geometry compared with stage-3 (bounds/triangles recorded at package verify); openings kept regular rectangles/arches except documented diamond/triangular/Palladian details; silhouette details checked against the fix instructions above. Independent re-judge owed; verdict remains HELD until then.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3/3.5/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Text-only: flat roof reads as a pyramid slab, zigzag glass entry/copper panels are small at one corner, and the reassigned exact-name footprint sits 199.2 m from the NRHP point.
footprintProblem: unsure-match

Assessment: Three NE facade segments with recessed middle, faceted zigzag glass entry with copper panel prism, continuous clerestory band and windowless dark-brick exterior follow Section 7.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
