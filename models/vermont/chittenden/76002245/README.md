---
nrhp_ref: '76002245'
name: Old Red Mill and Mill House (Boundary Increase)
state: vermont
county: Chittenden
city: Jericho
address: VT 15
gers_id: 586f5630-9614-4b4a-bc7c-89bf120a7078
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Cross-gabled main/north
  wing/storage ell articulation fixes stage-3 long low slab, no regression; still held: windows tiny green
  shards, veranda/bay window/vergeboard barely read, green foundation stripe overdone, identity reassigned.'
lon: -72.999842425
lat: 44.50454184166667
eave_height_m: 5.2
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76002245.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76002245.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76002245
quality:
  verdict: HELD
  score: 2.6
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Cross-gabled
    main/north wing/storage ell articulation fixes stage-3 long low slab, no regression; still held: windows
    tiny green shards, veranda/bay window/vergeboard barely read, green foundation stripe overdone, identity
    reassigned.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2
  - 2.5
  - 3
  - 2.5
footprint_problem: reassigned west house footprint; top candidate is the mill itself (72000113) rejected
  for this boundary-increase ref; wings/ell merged
sculpt: sculpt.py
anchor:
  lon: -72.999842425
  lat: 44.50454184166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000000df90c4dfe3f52c067e03609944046407262597afe3f52c080d250a390404640d819958afc3f52c0e0ac776e904046401aadfe63fc3f52c04f1432a193404640d214a694fc3f52c02bf697dd934046403d3ec681fc3f52c0a83f564b9540464013776110fd3f52c01fb86f5a954046401f813ffcfc3f52c04e36d4de964046408a90ba9dfd3f52c0ee2d9bef964046402b5a6f8afd3f52c0ac38d55a9840464054ed8964fe3f52c05f6d7b71984046400750429ffe3f52c0cc1b7112944046400df90c4dfe3f52c067e0360994404640
  bbox:
  - -72.9999159
  - 44.5044077
  - -72.9997797
  - 44.5046522
publishable: false
---

# 76002245 — Old Red Mill and Mill House (Boundary Increase)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- Old Red Mill House, 1.5-story frame clapboard house c.60ft west of mill, 3-bay main N-S ridge + center east gable + smaller north wing + storage ell, steep slate striped gable roofs, veranda east/south, bay window, vergeboard.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 586f5630 score 13.4, dist 26.6m, area 214m2; evidence []. Rejected neighbours: c04c3a04 (90, 0m), f0505177 (6, 34m). Anchor = footprint ring vertex-mean (-72.999842425, 44.50454184166667), never
the NRHP point ([-72.99954567999998, 44.50475003400004]). Identity: reassigned (see footprint problem).
Footprint problem: reassigned west house footprint; top candidate is the mill itself (72000113) rejected for this boundary-increase ref; wings/ell merged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 86°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 5 side bays, window bands [(1.0, 2.9)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.32, 0.34, 0.38];
   eave 4.4 m, roof ridge 8.0 m, overall 8.0 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.4/5** (massing_roof 2.5, openings_bays 2, features 2, materials_color 3, footprint_fit 2.5). Identity: reassigned (score 13.4, 26.6m, 213.9m2).
Largest discrepancy: Long low cream gable + veranda slab loses center east gable, north wing/storage ell articulation, bay window and vergeboard; windows tiny, striped slate roof plain dark.

Stage-5 changes, addressing that discrepancy first: centre front gable, north wing and storage ell articulated (was one low block), bay/arch window, veranda, vergeboard band, regular sash; striped slate noted, roof kept plain slate. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 5525e8c6435461ba1e12548fd3ec9086) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
