---
nrhp_ref: 1311313
name: Kind, J. Clarence, House
state: nevada
county: washoe
city: Reno
address: 751 Marsh Ave.
gers_id: 8208893f-376f-4bdc-9c13-75c8dc778c43
overture_version: 3
status: finished
held_reason: null
lon: -119.82277901
lat: 39.51842456
eave_height_m: 5.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001121.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001121.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001121
sculpt: sculpt.py
anchor:
  lon: -119.82277901
  lat: 39.51842456
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 0103000000010000000b00000068b3452da8f45dc06c4e6f905ac243405160a692a6f45dc0291f27f15ec24340b6af4d74a7f45dc05ebc1fb75fc243405c1c959ba8f45dc0a78efa905cc2434092b98d61a9f45dc09537763f5dc2434032699d02aaf45dc05a530f875bc243408c868c47a9f45dc066a5a4e25ac2434020b990a2a9f45dc0ba6180e959c24340f2c7fec3a7f45dc0dfb3644458c24340636cd73aa7f45dc0c0385dbb59c2434068b3452da8f45dc06c4e6f905ac24340
  bbox:
  - -119.8228766
  - 39.5183187
  - -119.8226668
  - 39.518546
publishable: true
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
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

# 05001121 — Kind, J. Clarence, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement, judged HELD), `stage-5.gltf` (judge-fix round =
candidate, pending independent re-judge; stage 4 was the judge gate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

1934 Tudor/Cotswold: false half-timbering, steep flared gabled roof, small panes/dormers, brick+stucco, asymmetrical, dominant front gable 1-story bedroom wing, brick first floor, half-timber stucco second, chimneys both ends. Photo1 stone/brick cottage front gable left, long roof right.

## Match decision

Top 8208893f score38.9 dist1.1m area186m2 score>=34; near-duplicate 221m2 candidate same house, top kept.
Chosen GERS `8208893f-376f-4bdc-9c13-75c8dc778c43` v3, score 38.9, dist 1.1 m,
area 185.9 m². Anchor = footprint ring vertex-mean (-119.82277901, 39.51842456),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -11..11 m, v -7.5..7.5 m
   at 60°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
4. Independent judge gate: HELD, mean 2.90 (scores 2.5/2.5/2.5/3/4).
5. Fix round: Rebalanced the barn-like mass (22x15 m to 17x10 m, lower eave/steeper roof with flared eaves), made the asymmetrical front bedroom gable dominant with trim half-timbered gable, grouped small-pane windows and diagonal timbers, brick first floor against half-timber/stucco upper band with vertical+diagonal timbers on front/back, and smaller small-pane dormers.
   Candidate = stage 5, pending independent re-judge.

## Palette / heights

Wall [0.6, 0.42, 0.32, 1] (brick), roof [0.36, 0.3, 0.25, 1], accent [0.88, 0.82, 0.72, 1].
Eave 5.6 m, total 8.8 m (nomination/photo proportion;
Overture height 4.309377193450928).

## Gaps / judge

Stage-3 independent judge HELD (mean 2.90); stage-5 fix applied
against the judge's largest discrepancy (see JUDGE.md), pending independent
re-judge — no pass claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 05001121 Kind, J. Clarence, House

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2.5/2.5/2.5/3/4 = 2.90
Verdict: HELD
Largest discrepancy: Long barn-like mass buries the dominant front gable; false half-timbering and brick/stucco story distinction absent.
footprintProblem: none

## Assessment
Steep flared roof, dormers and end chimneys present on a good footprint, but Tudor/Cotswold identity is weak.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Rebalance to asymmetrical front-gable composition, add half-timber/stucco upper and small-pane dormers.

## Stage-5 fix applied (fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927; not a re-judge)
Rebalanced the barn-like mass (22x15 m to 17x10 m, lower eave/steeper roof with flared eaves), made the asymmetrical front bedroom gable dominant with trim half-timbered gable, grouped small-pane windows and diagonal timbers, brick first floor against half-timber/stucco upper band with vertical+diagonal timbers on front/back, and smaller small-pane dormers.
Regression/detail self-check by fix agent: stage-5 geometry compared with stage-3 (bounds/triangles recorded at package verify); openings kept regular rectangles/arches except documented diamond/triangular/Palladian details; silhouette details checked against the fix instructions above. Independent re-judge owed; verdict remains HELD until then.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3.5/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: Long barn-like mass still buries the dominant front bedroom gable; flared eaves and small-pane dormers read weakly.
footprintProblem: none

Assessment: Brick first floor against half-timber/stucco upper band with diagonal timbers, grouped small-pane windows, asymmetrical front gable and end chimneys match Section 7/Photo 1.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
