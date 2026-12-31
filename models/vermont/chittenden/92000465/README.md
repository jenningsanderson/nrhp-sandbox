---
nrhp_ref: '92000465'
name: Richmond Underwear Company Building
state: vermont
county: Chittenden
city: Richmond
address: Millet St.
gers_id: 93d25fca-63e4-4432-a232-ae33b9346abd
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Long clapboard
  factory, centre cupola, porch and dense regular sash fix stage-3 tiny cupola/sparse dots, no regression;
  still held below pass bar: cupola small/plain, loading features absent, sash detail coarse.'
lon: -72.9935085
lat: 44.406765750000005
eave_height_m: 7.2
total_height_m: 15.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000465.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000465.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000465
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Long clapboard
    factory, centre cupola, porch and dense regular sash fix stage-3 tiny cupola/sparse dots, no regression;
    still held below pass bar: cupola small/plain, loading features absent, sash detail coarse.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 4
footprint_problem: none; point-in footprint
sculpt: sculpt.py
anchor:
  lon: -72.9935085
  lat: 44.406765750000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a9007388933f52c0d03f660c183446402e6ddd729a3f52c01d5e6b4a0d3446407de5e6c0973f52c0372273c009344640f7787cd6903f52c0ea036e8214344640a9007388933f52c0d03f660c18344640
  bbox:
  - -72.9938018
  - 44.4065476
  - -72.9932152
  - 44.4069839
publishable: false
---

# 92000465 — Richmond Underwear Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- 1900 Richmond Underwear Company Building, 2-story wood-frame clapboard factory 52ft wide x 150ft deep 7x16 bays, gable front, standing-seam metal roof, center cupola, 2/2 sash, loading dock removed.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 93d25fca score 90.0, dist 0.0m, area 881m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 58a0e328 (13, 27m), 1d0f9bd3 (10, 30m). Anchor = footprint ring vertex-mean (-72.9935085, 44.406765750000005), never
the NRHP point ([-72.99333777599998, 44.40687338200007]). Identity: confident.
Footprint problem: none; point-in footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 47°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   7 front bays, 16 side bays, window bands [(1.0, 3.0), (4.2, 6.4)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.55, 0.57, 0.58];
   eave 7.2 m, roof ridge 11.6 m, overall 15.9 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.1/5** (massing_roof 3.5, openings_bays 2, features 2.5, materials_color 3.5, footprint_fit 4). Identity: confident (score 90.0, point-in, 881.4m2).
Largest discrepancy: Long cream gable factory with grey metal roof reads, but center cupola is a tiny slab, windows tiny sparse dots vs 7x16 bays of 2/2 sash, front porch/loading features absent.

Stage-5 changes, addressing that discrepancy first: full centre cupola with louvered arches and pyramid cap (was tiny slab), regular 7x16-bay dark 2/2 sash, front porch/loading door. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 80f1fb3e96ace54db26a198285f011f7) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
