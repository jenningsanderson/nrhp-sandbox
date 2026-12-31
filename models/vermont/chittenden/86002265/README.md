---
nrhp_ref: '86002265'
name: Allen, Ethan, Homestead
state: vermont
county: Chittenden
city: Burlington
address: Off Van Patten Pkwy.
gers_id: 41317328-cddd-4827-a178-f9784e7450f2
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Weathered clapboard
  tone, centre chimney and small gable mass fix stage-3 cream/tiny-chimney read, no regression; still
  held: 3x2-bay rhythm does not read, windows X-shards/sparse, identity reassigned in museum complex.'
lon: -73.23117495
lat: 44.508252999999996
eave_height_m: 3.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002265.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002265.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002265
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Weathered clapboard
    tone, centre chimney and small gable mass fix stage-3 cream/tiny-chimney read, no regression; still
    held: 3x2-bay rhythm does not read, windows X-shards/sparse, identity reassigned in museum complex.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2
  - 2.5
  - 3
  - 3
footprint_problem: 'assumptive: chosen 86m2 10.8x8.0m footprint closest to 34x24ft house in museum complex,
  NRHP point ~540m north; named museum footprint is museum building'
sculpt: sculpt.py
anchor:
  lon: -73.23117495
  lat: 44.508252999999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000020f939f4cc4e52c0f3203d450e414640b64b1b0ecb4e52c071766b990c414640a4face2fca4e52c016f71f990e4146400fa8ed15cc4e52c098a1f1441041464020f939f4cc4e52c0f3203d450e414640
  bbox:
  - -73.2312594
  - 44.508197
  - -73.2310905
  - 44.508309
publishable: false
---

# 86002265 — Allen, Ethan, Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- Ethan Allen Homestead house, 34x24ft 1.5-story post-and-beam clapboard, 3x2 bays, center chimney, wood shingle gable roof, plain trim; museum buildings separate.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 41317328 score 30.0, dist 536.3m, area 86m2; evidence ['polygon-overlap 1.00']. Rejected neighbours: 8ae58854 (48, 538m), 4b4c8730 (45, 575m). Anchor = footprint ring vertex-mean (-73.23117495, 44.508252999999996), never
the NRHP point ([-73.23139574534055, 44.51313448965316]). Identity: reassigned (see footprint problem).
Footprint problem: assumptive: chosen 86m2 10.8x8.0m footprint closest to 34x24ft house in museum complex, NRHP point ~540m north; named museum footprint is museum building.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 148°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 2 side bays, window bands [(0.9, 2.7)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.45, 0.34, 0.26];
   eave 3.8 m, roof ridge 7.0 m, overall 7.0 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.7/5** (massing_roof 3.5, openings_bays 2, features 2.5, materials_color 2.5, footprint_fit 3). Identity: reassigned (score 30.0, 536.3m, 86.3m2).
Largest discrepancy: Small gable house mass fits 34x24ft form, but windows X/triangle shapes, center chimney tiny, cream walls vs weathered clapboard, 3x2-bay rhythm does not read.

Stage-5 changes, addressing that discrepancy first: regular 3x2-bay dark sash with shutters (was X/triangle shapes), full centre chimney, weathered clapboard tone. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 4151610df1840c4ada38e09a41dea1eb) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
