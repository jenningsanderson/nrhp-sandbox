---
nrhp_ref: '99001272'
name: Howard Mortuary Chapel
state: vermont
county: Chittenden
city: Burlington
address: 455 North Ave.
gers_id: cdc280e0-8d46-472e-bfea-e8e8e6f8a0a9
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Entrance porch,
  bellcote, buttress/watertable strips and purple lancets fix stage-3 slab porch, no regression; still
  held: bellcote small, buttresses/stained-glass detail coarse, redstone texture flat.'
lon: -73.2291894
lat: 44.492442475000004
eave_height_m: 5.8
total_height_m: 12.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001272.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001272.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001272
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Entrance porch,
    bellcote, buttress/watertable strips and purple lancets fix stage-3 slab porch, no regression; still
    held: bellcote small, buttresses/stained-glass detail coarse, redstone texture flat.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3
  - 3.5
  - 3
footprint_problem: reassigned named 'Howard Mortuary Chapel' 120m from offset point; top candidate near
  cemetery gate rejected
sculpt: sculpt.py
anchor:
  lon: -73.2291894
  lat: 44.492442475000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e5a0df52a94e52c09702d2fe073f46409700fc53aa4e52c089343b9c0a3f46409c2a29c1ac4e52c07fa65eb7083f4640eaca0cc0ab4e52c0f7b41e19063f4640e5a0df52a94e52c09702d2fe073f4640
  bbox:
  - -73.2292941
  - 44.4923736
  - -73.2290847
  - 44.4925113
publishable: false
---

# 99001272 — Howard Mortuary Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- Howard Mortuary Chapel, High Victorian Gothic redstone ashlar, limestone trim/watertable, steep purple slate gable banded shingles, entrance porch/bellcote east front, buttresses, stained-glass lancets, 3-bay east wall.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen cdc280e0 score 25.0, dist 120.2m, area 136m2, named 'Howard Mortuary Chapel'; evidence ["name-sim 1.00 'Howard Mortuary Chapel'"]. Rejected neighbours: 72ccbec2 (32, 8m), 7a223907 (13, 27m). Anchor = footprint ring vertex-mean (-73.2291894, 44.492442475000004), never
the NRHP point ([-73.22971428399995, 44.49351357300003]). Identity: reassigned (see footprint problem).
Footprint problem: reassigned named 'Howard Mortuary Chapel' 120m from offset point; top candidate near cemetery gate rejected.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 29°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 4 side bays, window bands [(1.2, 4.8)].
3. Materials/refinement: ashlar texture, wall [0.58, 0.36, 0.3], roof [0.38, 0.32, 0.42];
   eave 5.8 m, roof ridge 10.6 m, overall 10.8 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.8/5** (massing_roof 3, openings_bays 2.5, features 2, materials_color 3.5, footprint_fit 3). Identity: reassigned (score 25.0, 120.2m, 135.8m2).
Largest discrepancy: Steep purple slate gable and redstone mass read, but entrance porch is a slab, bellcote and buttresses absent, stained-glass lancets jagged cream shapes, limestone trim/watertable lost.

Stage-5 changes, addressing that discrepancy first: entrance porch with gable (was slab), bellcote, buttresses, limestone watertable/trim, regular stained-glass lancets, banded slate strips. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 4eae6b94c59b90d58096d90c28dad677) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
