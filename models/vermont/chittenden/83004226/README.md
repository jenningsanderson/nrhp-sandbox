---
nrhp_ref: '83004226'
name: Tracy, Lee, House
state: vermont
county: Chittenden
city: Shelburne
address: US 7
gers_id: f608b103-f8eb-4127-a55d-922b20ed496a
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Brick gable house,
  verandah and rear ells with arched sash fix stage-3 slab verandah, no regression; still held: Gothic
  dormer, French doors and bay window do not read, windows sparse, assumptive match.'
lon: -73.22742361666667
lat: 44.38190491666666
eave_height_m: 7.0
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004226.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004226.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004226
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Brick gable house,
    verandah and rear ells with arched sash fix stage-3 slab verandah, no regression; still held: Gothic
    dormer, French doors and bay window do not read, windows sparse, assumptive match.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.5
  - 3.5
  - 3
footprint_problem: assumptive nearest 22m; ells merged in outline
sculpt: sculpt.py
anchor:
  lon: -73.22742361666667
  lat: 44.38190491666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000063d34a21904e52c046072461df304640ac1853558d4e52c02922c32ade304640b83cd68c8c4e52c0390b7bdae1304640f3203d458e4e52c033ece698e2304640e73004a58d4e52c00833b78ce53046402e6700b98e4e52c09677d503e630464063d34a21904e52c046072461df304640
  bbox:
  - -73.227547
  - 44.38178
  - -73.2273285
  - 44.3820195
publishable: false
---

# 83004226 — Tracy, Lee, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- c.1875 Lee Tracy House, Italianate/Gothic brick 3x2-bay 2.5-story, steep N-S gable roof, rear ells, east facade French doors, Gothic dormer center, 1-story verandah east/south, bay window south, segmental-arch 2/2 sash.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen f608b103 score 18.1, dist 21.9m, area 243m2; evidence ['dist 21.9m']. Rejected neighbours: e23713cf (15, 25m), af24f3f4 (13, 27m). Anchor = footprint ring vertex-mean (-73.22742361666667, 44.38190491666666), never
the NRHP point ([-73.22781100699996, 44.38176146200004]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive nearest 22m; ells merged in outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 73°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 2 side bays, window bands [(1.0, 3.2), (4.4, 6.4)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.25, 0.25, 0.27];
   eave 7.0 m, roof ridge 11.0 m, overall 11.0 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.9/5** (massing_roof 3, openings_bays 2.5, features 2.5, materials_color 3.5, footprint_fit 3). Identity: assumptive-nearest (score 18.1, 21.9m, 242.9m2).
Largest discrepancy: Brick gable + verandah slab reads in outline, but Gothic dormer tiny, windows sparse cream, French doors/bay window/segmental-arch sash absent, rear ells merged indistinctly.

Stage-5 changes, addressing that discrepancy first: Gothic dormer, verandah wrapping front+side, bay window, French doors, segmental-arch dark sash, rear ells articulated. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 40b5c1ecb148575e16e9567a3b871cf0) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
