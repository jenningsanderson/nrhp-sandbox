---
nrhp_ref: 225
name: Withers Log House
state: nevada
county: washoe
city: Crystal Bay
address: 344 Wassou
gers_id: bd6b2db6-1928-40fd-b03f-5d8a1eb45b4c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -120.00254377391305
lat: 39.23651210869565
eave_height_m: 3.9
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000341.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000341.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000341
sculpt: sculpt.py
anchor:
  lon: -120.00254377391305
  lat: 39.23651210869565
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 01030000000100000018000000af7378ad29005ec00b28d4d3479e4340bbc271cf29005ec070630edd479e43402c1f93d629005ec02398b4f3479e4340913d8c5a2b005ec0beece8c9469e434079cdab3a2b005ec08fde1566469e4340379666a92b005ec0d6485c11469e4340ccf918622b005ec071f9b42f459e43408abf37972c005ec07eef2543449e4340ded737e62b005ec0b5c6a013429e43408b0d277a2a005ec04ffbf72a439e4340555689682a005ec05bd7c3f2429e4340cd78b6a228005ec0a269e44e449e434027aa12c028005ec0bf3ad8ac449e434033a083d327005ec054e00962459e43403fd873e327005ec0cb863595459e4340a489778027005ec01ee1b4e0459e4340031ce7db27005ec01d514601479e4340c8e9904028005ec0a07719b4469e4340ebbf739428005ec0c33357bc479e434086f766e528005ec0bed2437e479e434068c7b20529005ec0ac1f9be4479e4340500f1b7629005ec05eca0a8f479e43401481a09229005ec0ff1df6e7479e4340af7378ad29005ec00b28d4d3479e4340
  bbox:
  - -120.0027216
  - 39.2363915
  - -120.002411
  - 39.2365708
publishable: false
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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

# 00000341 — Withers Log House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement, judged HELD), `stage-5.gltf` (judge-fix round =
candidate, pending independent re-judge; stage 4 was the judge gate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

1931 1.5-story log house, steep main side gable crossed by lower gables (cruciform roofline), wood-shingle gable ends, composition shingles, grouped six-light casements, stone chimney/fireplace, porch to lake. Photo1 steep crossed gables viewed NE.

## Match decision

Top bd6b2db6 score16.2 dist23.8m area280m2 assumptive <=25m; footprint larger than house (terraces/merged), main block modelled inside it, flagged.
Chosen GERS `bd6b2db6-1928-40fd-b03f-5d8a1eb45b4c` v2, score 16.2, dist 23.8 m,
area 280.4 m². Anchor = footprint ring vertex-mean (-120.00254377391305, 39.23651210869565),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -9..9 m, v -6..6 m
   at 26°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
4. Independent judge gate: HELD, mean 2.50 (scores 3/2.5/2.5/2.5/2).
5. Fix round: Shrank main block inside the oversize/merged footprint (18x12 m to 14.4x9.6 m), raised log walls (eave 3.4 to 3.9 m, ridge lowered to 7.8 m so roof no longer dominates), grouped narrow six-light casements in triples, horizontal log-course bands, tapered stacked stone chimney/fireplace mass, shingle gable ends, and an open railed porch with steps instead of a full-width slab; log-brown/shingle/stone palette replaces clapboard colours.
   Candidate = stage 5, pending independent re-judge.

## Palette / heights

Wall [0.36, 0.24, 0.15, 1] (clapboard), roof [0.3, 0.26, 0.22, 1], accent [0.55, 0.42, 0.28, 1].
Eave 3.4 m, total 8.2 m (nomination/photo proportion;
Overture height 4.933746337890625).

## Gaps / judge

Stage-3 independent judge HELD (mean 2.50); stage-5 fix applied
against the judge's largest discrepancy (see JUDGE.md), pending independent
re-judge — no pass claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 00000341 Withers Log House

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/2.5/2.5/2.5/2 = 2.50
Verdict: HELD
Largest discrepancy: Main block is oversized/low under a dominant roof; grouped six-light casements, log construction and stone fireplace/chimney do not read, porch is a slab.
footprintProblem: too-big

## Assessment
Crossed steep gables/cruciform roofline present, but footprint is larger than the house (terraces/merged, 280 m2, 23.8 m) and model fills too much of it.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Shrink main block inside footprint, raise log walls, model grouped casements and stone chimney, use log/shingle palette not clapboard.

## Stage-5 fix applied (fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927; not a re-judge)
Shrank main block inside the oversize/merged footprint (18x12 m to 14.4x9.6 m), raised log walls (eave 3.4 to 3.9 m, ridge lowered to 7.8 m so roof no longer dominates), grouped narrow six-light casements in triples, horizontal log-course bands, tapered stacked stone chimney/fireplace mass, shingle gable ends, and an open railed porch with steps instead of a full-width slab; log-brown/shingle/stone palette replaces clapboard colours.
Regression/detail self-check by fix agent: stage-5 geometry compared with stage-3 (bounds/triangles recorded at package verify); openings kept regular rectangles/arches except documented diamond/triangular/Palladian details; silhouette details checked against the fix instructions above. Independent re-judge owed; verdict remains HELD until then.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Crossed gables still merge under a dominant roof and the stone fireplace/chimney reads small; 280 m2 merged/terrace footprint remains far larger than the log house despite the shrunk block.
footprintProblem: too-big

Assessment: Shrunk block, raised log walls with log-course bands, grouped six-light casements, railed porch and shingle/log palette all read in two-azimuth renders and match Section 7/Photo 1 better than stage 3.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
