---
nrhp_ref: 786702
name: Field Matron's Cottage
state: nevada
county: washoe
city: Reno
address: 1995 E. Second St.
gers_id: 3a50c646-1a88-4ee4-bee0-70a14094ec66
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.78648599166667
lat: 39.527801141666664
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000416.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000416.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000416
sculpt: sculpt.py
anchor:
  lon: -119.78648599166667
  lat: 39.527801141666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 0103000000010000000d000000871b4bb354f25dc0dc43673e8cc34340db19a6b654f25dc0697c15cf8fc34340b1b101c754f25dc0d4bc3ece8fc3434010d143c854f25dc0808a993391c34340e0185d3956f25dc02d8c3e3091c3434081f91a3856f25dc028bb99d18fc3434051757e4056f25dc03ffd67cd8fc343408615134056f25dc045a6327b8fc343401515168156f25dc045a6327b8fc343402136fd7e56f25dc0edf0d7648dc343400fb4024356f25dc082b0ae658dc34340b094c04156f25dc089450c3b8cc34340871b4bb354f25dc0dc43673e8cc34340
  bbox:
  - -119.7865298
  - 39.527717
  - -119.7864197
  - 39.5278687
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a558ba99-df9a-4c6c-af6d-d579749e8a49
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: unsure-match
---

# 03000416 — Field Matron's Cottage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement, judged HELD), `stage-5.gltf` (judge-fix round =
candidate, pending independent re-judge; stage 4 was the judge gate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

Stewart-vernacular rubble stone cottage 1.5-story, jerkin-head gable composition shingles wide eaves knee braces front gable, wood-shingle gable ends, two stone chimneys west+north walls tooth caps, shallow full-length front porch concrete/stone no railing 4 steps, casements deep sills, rear T-111 addition. Photo1 stone cottage jerkin roof, porch left.

## Match decision

Top 3a50c646 score24.0 dist16.0m area143m2 assumptive <=25m, name Reno Sparks Cultural Resource Program.
Chosen GERS `3a50c646-1a88-4ee4-bee0-70a14094ec66` v3, score 24.0, dist 16.0 m,
area 143.1 m². Anchor = footprint ring vertex-mean (-119.78648599166667, 39.527801141666664),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -8..8 m, v -4.6..4.6 m
   at 90°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
4. Independent judge gate: HELD, mean 3.20 (scores 3.5/3/3/3.5/3).
5. Fix round: Modelled the jerkin head by shortening the main gable and clipping both ends with lower hip caps, wood-shingle gable-end lap lines, diagonal knee braces under the front porch roof at each post, shortened stone chimneys with tooth caps, deep window sills, and a distinct lower rear T-111 addition in board material with its own shed roof.
   Candidate = stage 5, pending independent re-judge.

## Palette / heights

Wall [0.58, 0.5, 0.4, 1] (stone), roof [0.45, 0.42, 0.4, 1], accent [0.66, 0.57, 0.46, 1].
Eave 3.6 m, total 6.4 m (nomination/photo proportion;
Overture height 2.6267943382263184).

## Gaps / judge

Stage-3 independent judge HELD (mean 3.20); stage-5 fix applied
against the judge's largest discrepancy (see JUDGE.md), pending independent
re-judge — no pass claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 03000416 Field Matron's Cottage

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: Jerkin-head/knee-brace front gable and wood-shingle gable ends do not read; chimneys are too tall/plain.
footprintProblem: unsure-match

## Assessment
Rubble-stone 1.5-story cottage, wide-eave gable, full front porch and two stone chimneys present; match is assumptive at 16 m.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Model jerkin head, knee braces, shingle gables, tooth chimney caps and rear addition distinction.

## Stage-5 fix applied (fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927; not a re-judge)
Modelled the jerkin head by shortening the main gable and clipping both ends with lower hip caps, wood-shingle gable-end lap lines, diagonal knee braces under the front porch roof at each post, shortened stone chimneys with tooth caps, deep window sills, and a distinct lower rear T-111 addition in board material with its own shed roof.
Regression/detail self-check by fix agent: stage-5 geometry compared with stage-3 (bounds/triangles recorded at package verify); openings kept regular rectangles/arches except documented diamond/triangular/Palladian details; silhouette details checked against the fix instructions above. Independent re-judge owed; verdict remains HELD until then.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Jerkin-head/knee-brace detail and wood-shingle gable ends still read weakly, rear T-111 addition is a plain slab, and the assumptive match is 16.0 m away (score 24.0).
footprintProblem: unsure-match

Assessment: Full-length porch with posts/braces, shortened tooth-cap stone chimneys, deep sills and distinct rear addition match Section 7/Photo 1; rubble-stone palette correct.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
