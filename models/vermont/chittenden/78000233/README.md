---
nrhp_ref: '78000233'
name: Old Ohavi Zedex Synagogue
state: vermont
county: Chittenden
city: Burlington
address: Archibald and Hyde Sts.
gers_id: a61184fd-0005-4b40-8cd5-cc750fb33240
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Full-depth gable
  mass, apsidal rear and pointed-arch side bays fix stage-3 front fragment, no regression; still held:
  apse is blank cream cylinder, oculus/Star of David is a half-disc, front openings blank, glazing oversized
  X-shards.'
lon: -73.20699035
lat: 44.4884191
eave_height_m: 5.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000233.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000233.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000233
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Full-depth gable
    mass, apsidal rear and pointed-arch side bays fix stage-3 front fragment, no regression; still held:
    apse is blank cream cylinder, oculus/Star of David is a half-disc, front openings blank, glazing oversized
    X-shards.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 2.5
  - 3
  - 2.5
footprint_problem: assumptive nearest 2.5m but footprint is front fragment of 35x60ft building; modelled
  fragment mass, full depth extends beyond
sculpt: sculpt.py
anchor:
  lon: -73.20699035
  lat: 44.4884191
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008d9eb6a13d4d52c0a563737a833e464027cdd545404d52c0447ddcc8863e4640a94c3107414d52c03fda498e853e4640101e12633e4d52c0a0c0e03f823e46408d9eb6a13d4d52c0a563737a833e4640
  bbox:
  - -73.207094
  - 44.4883499
  - -73.2068867
  - 44.4884883
publishable: false
---

# 78000233 — Old Ohavi Zedex Synagogue

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- Old Ohavi Zedex Synagogue, 35x60ft high 1-story gable wood frame, brick veneer front/sides clapboard rear, 3x7 bays pointed-arch openings, oculus with Star of David in gable (not modelled), apsidal rear, mortuary separate.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen a61184fd score 37.5, dist 2.5m, area 94m2; evidence ['dist 2.5m']. Rejected neighbours: e3d34263 (37, 3m), 63f14112 (35, 5m). Anchor = footprint ring vertex-mean (-73.20699035, 44.4884191), never
the NRHP point ([-73.20685507399998, 44.488385813000036]). Identity: matched (score>=34).
Footprint problem: assumptive nearest 2.5m but footprint is front fragment of 35x60ft building; modelled fragment mass, full depth extends beyond.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 139°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 7 side bays, window bands [(1.2, 4.6)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.25, 0.25, 0.27];
   eave 5.6 m, roof ridge 9.2 m, overall 9.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.1/5** (massing_roof 2.5, openings_bays 1.5, features 1.5, materials_color 3, footprint_fit 2). Identity: matched (score 37.5, 2.5m, 94.5m2).
Largest discrepancy: Narrow front-fragment mass: side shows 1-2 windows vs 3x7 pointed-arch bays, front openings jagged cream shards, oculus/Star of David and apsidal rear absent, clapboard rear not distinguished.

Stage-5 changes, addressing that discrepancy first: full 35x60ft depth modelled beyond the front-fragment footprint: 3x7 pointed-arch bays in dark glass, oculus with plain star bars, apsidal clapboard rear. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 d49244cfe9bc2bfc44c1062da9882b9a) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
