---
nrhp_ref: '73000271'
name: Old Stone House
state: vermont
county: Chittenden
city: Winooski
address: 73 E. Allen St.
gers_id: 4aa6a1e1-31f7-496f-8281-7c18c9d3e653
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Paired end chimneys,
  half-fan gable lights, clapboard rear addition and 5-bay front fix stage-3 single-chimney/sparse front,
  no regression; still held: sash+shutters render as X-shards, half-fan is a bowtie, rear addition is
  blank cream.'
lon: -73.18311525
lat: 44.4911980375
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000271.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000271.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000271
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Paired end chimneys,
    half-fan gable lights, clapboard rear addition and 5-bay front fix stage-3 single-chimney/sparse front,
    no regression; still held: sash+shutters render as X-shards, half-fan is a bowtie, rear addition is
    blank cream.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3
  - 3.5
  - 3.5
footprint_problem: none; point-in footprint, rear addition merged
sculpt: sculpt.py
anchor:
  lon: -73.18311525
  lat: 44.4911980375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000031df0bddb64b52c057f61384e13e4640307a13e8b84b52c057f61384e13e46401e543df4b84b52c0879455c7e03e4640c5f13279b94b52c004125ecce03e4640e34ff97cb94b52c0becd2c53dd3e4640f0becf5db74b52c0becd2c53dd3e4640f0becf5db74b52c01da21babde3e464031df0bddb64b52c02fdffab0de3e464031df0bddb64b52c057f61384e13e4640
  bbox:
  - -73.1831963
  - 44.4911293
  - -73.1830361
  - 44.4912572
publishable: false
---

# 73000271 — Old Stone House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- 1789-90 Old Stone House, 2-story stone colonial, 5 bays long end to street, gable roof half-fan lights in gable ends, 12/12 sash, wood clapboard rear addition.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 4aa6a1e1 score 90.0, dist 0.0m, area 163m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 1c140f5e (29, 11m), 60ecb548 (20, 20m). Anchor = footprint ring vertex-mean (-73.18311525, 44.4911980375), never
the NRHP point ([-73.18312312199998, 44.49125186800006]). Identity: confident.
Footprint problem: none; point-in footprint, rear addition merged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 90°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 2 side bays, window bands [(0.9, 2.7), (3.6, 5.2)].
3. Materials/refinement: ashlar texture, wall [0.66, 0.6, 0.52], roof [0.25, 0.25, 0.27];
   eave 5.6 m, roof ridge 8.6 m, overall 8.6 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.0/5** (massing_roof 3.5, openings_bays 2.5, features 2.5, materials_color 3, footprint_fit 3.5). Identity: confident (score 90.0, point-in, 162.7m2).
Largest discrepancy: Stone gable mass reads, but 5-bay street front is sparse cream/triangle windows, only one central chimney vs paired end chimneys in photo, half-fan gable lights and clapboard rear addition do not read.

Stage-5 changes, addressing that discrepancy first: paired end chimneys (was one central), half-fan gable lights both ends, white clapboard rear addition, regular 5-bay front with dark sash + shutters. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 6518076e2676e20c62a0997d2285d756) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
