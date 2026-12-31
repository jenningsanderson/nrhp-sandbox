---
nrhp_ref: '97000645'
name: Moquin's Bakery
state: vermont
county: Chittenden
city: Burlington
address: 78 Rose St.
gers_id: 7a5f792e-531b-4ee5-9719-83cb7fbde4c8
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Pilaster/belt bands,
  appendages, skylight and dense segmental-arch windows fix stage-3 corner-stripe block, no regression;
  still held below pass bar: corbeled parapet/terra-cotta coping coarse, appendages plain.'
lon: -73.21623191666667
lat: 44.486958066666666
eave_height_m: 8.4
total_height_m: 9.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000645.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000645.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000645
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Pilaster/belt
    bands, appendages, skylight and dense segmental-arch windows fix stage-3 corner-stripe block, no regression;
    still held below pass bar: corbeled parapet/terra-cotta coping coarse, appendages plain.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3.5
footprint_problem: none; point-in footprint, appendages merged in outline
sculpt: sculpt.py
anchor:
  lon: -73.21623191666667
  lat: 44.486958066666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006c4e6f90da4d52c0488cf9145b3e46407e2f2a4eda4d52c0d08e650b523e464090550042da4d52c0c55cad6e503e4640cab4ecffd24d52c05aa6badb503e4640d0d0e407d34d52c0775d09ee513e4640db4df04dd34d52c0481630815b3e46406c4e6f90da4d52c0488cf9145b3e4640
  bbox:
  - -73.2164651
  - 44.4868296
  - -73.2160034
  - 44.4871675
publishable: false
---

# 97000645 — Moquin's Bakery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- Moquin's Bakery, 2-story flat-roof brick industrial c.128x121ft 7x13 bays, 1-story north/south appendages, brick pilasters, corbeled belt/parapet, terra-cotta coping, skylight rear, segmental-arch windows.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 7a5f792e score 90.0, dist 0.0m, area 1274m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 786d328b (25, 15m), 4bbf8db8 (20, 20m). Anchor = footprint ring vertex-mean (-73.21623191666667, 44.486958066666666), never
the NRHP point ([-73.21632649299994, 44.48709363300003]). Identity: confident.
Footprint problem: none; point-in footprint, appendages merged in outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 92°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   7 front bays, 13 side bays, window bands [(0.9, 3.6), (4.8, 7.8)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.25, 0.25, 0.27];
   eave 8.4 m, roof ridge 9.4 m, overall 9.4 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.9/5** (massing_roof 3, openings_bays 2.5, features 2, materials_color 3.5, footprint_fit 3.5). Identity: confident (score 90.0, point-in, 1274.4m2).
Largest discrepancy: Square flat-roof brick block with cream stripe windows at corner: pilasters, corbeled belt/parapet, terra-cotta coping, 1-story appendages and skylight absent.

Stage-5 changes, addressing that discrepancy first: pilasters, corbeled belt and terra-cotta coping, 1-story appendages and rear skylight; regular segmental-arch dark windows on all sides (was corner stripes). Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 fdf5b4896c20ca30e8a28761318273f5) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
