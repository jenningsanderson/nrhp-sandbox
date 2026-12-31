---
nrhp_ref: '83003208'
name: Kelsey, Martin L., House
state: vermont
county: Chittenden
city: Burlington
address: 43 Elmwood Ave
gers_id: 4bcc70da-e78a-4205-8e9d-bf5f3cb238d0
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Steep mansard with
  dormers, entrance porch and rear ell fix stage-3 long flat tan box, no regression; still held: mansard/dormer
  junction chaotic, stickwork/bay window/fish-scale bands absent, windows sparse.'
lon: -73.214026325
lat: 44.4811427875
eave_height_m: 7.0
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003208.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003208.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003208
quality:
  verdict: HELD
  score: 2.6
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Steep mansard
    with dormers, entrance porch and rear ell fix stage-3 long flat tan box, no regression; still held:
    mansard/dormer junction chaotic, stickwork/bay window/fish-scale bands absent, windows sparse.'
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
footprint_problem: point-in but outline merged with rear garage/long ell; modelled main house mass within
  merged outline
sculpt: sculpt.py
anchor:
  lon: -73.214026325
  lat: 44.4811427875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a140e955ae4d52c0257bdf53943d4640f46c567dae4d52c0a0426447993d4640e4ce96bdb64d52c09a852cc1983d46400e20329bb64d52c0eaec6470943d4640744a9b05b54d52c05b608f89943d4640ebc2b414b54d52c03c6fbe6c963d4640b201c754b04d52c0b948ebb9963d4640be0ba540b04d52c0a2cad534943d4640a140e955ae4d52c0257bdf53943d4640
  bbox:
  - -73.2142786
  - 44.4810854
  - -73.2137656
  - 44.4812402
publishable: false
---

# 83003208 — Kelsey, Martin L., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- Martin L. Kelsey House, 3-story 3-bay Late Victorian Stick/Second Empire, steep mansard dormers, clapboard/stickwork, gray/green slate fish-scale bands, entrance porch, bay window, redstone foundation.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 4bcc70da score 90.0, dist 0.0m, area 460m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 30c0f903 (31, 9m), fcee8d0d (26, 14m). Anchor = footprint ring vertex-mean (-73.214026325, 44.4811427875), never
the NRHP point ([-73.21399089499994, 44.48120549200007]). Identity: confident.
Footprint problem: point-in but outline merged with rear garage/long ell; modelled main house mass within merged outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 2°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 5 side bays, window bands [(1.0, 3.2), (4.4, 6.8), (7.6, 8.6)].
3. Materials/refinement: clapboard texture, wall [0.9, 0.86, 0.76], roof [0.32, 0.34, 0.38];
   eave 8.8 m, roof ridge 12.6 m, overall 12.6 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 1.8/5** (massing_roof 1.5, openings_bays 1.5, features 1.5, materials_color 2.5, footprint_fit 2). Identity: confident (score 90.0, point-in, 459.8m2).
Largest discrepancy: Long flat tan box: steep mansard with dormers, stickwork, entrance porch, bay window and fish-scale slate bands absent; windows hairlines.

Stage-5 changes, addressing that discrepancy first: documented main house inside merged outline (was long flat box): steep mansard with dormers and fish-scale bands, stickwork strips, entrance porch, bay window, regular dark sash. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 a6d30b1fd6aada2dfdb394891cbec8ab) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
