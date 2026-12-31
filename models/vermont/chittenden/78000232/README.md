---
nrhp_ref: '78000232'
name: Galusha House
state: vermont
county: Chittenden
city: Jericho
address: S of Jericho
gers_id: 2737e063-722e-476c-b897-fbdd608918ca
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Brick 5-bay main,
  brick/wood ells and brick chimneys fix stage-3 missing ells/cream chimneys, no regression; still held:
  pedimented portico does not read, wood ell looks detached cream, windows X-shards, assumptive match.'
lon: -72.99347383333334
lat: 44.50246533333333
eave_height_m: 6.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000232.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000232.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000232
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Brick 5-bay main,
    brick/wood ells and brick chimneys fix stage-3 missing ells/cream chimneys, no regression; still held:
    pedimented portico does not read, wood ell looks detached cream, windows X-shards, assumptive match.'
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
footprint_problem: assumptive nearest 10m; ells split/merged, modelled main block
sculpt: sculpt.py
anchor:
  lon: -72.99347383333334
  lat: 44.50246533333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003037ce5c963f52c0616f62484e40464079aae8b4933f52c0616f62484e40464091ecb6b0933f52c0058882195340464031b0332a953f52c0058882195340464031b0332a953f52c01e1840f8504046403037ce5c963f52c01e1840f8504046403037ce5c963f52c0616f62484e404640
  bbox:
  - -72.9935524
  - 44.502389
  - -72.9933893
  - 44.502536
publishable: false
---

# 78000232 — Galusha House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- 1809 Galusha House, 2.5-story brick common bond 5x2 bays, gable roof, c.1790 1-story brick rear ell + wood ell, pedimented portico center east front, denticulated cornice, jack-arch lintels, shutters.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 2737e063 score 30.0, dist 10.0m, area 169m2; evidence ['dist 10.0m']. Rejected neighbours: 34cf1d08 (25, 15m), 2636215b (0, 298m). Anchor = footprint ring vertex-mean (-72.99347383333334, 44.50246533333333), never
the NRHP point ([-72.99332889099998, 44.502615422000076]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive nearest 10m; ells split/merged, modelled main block.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 90°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 2 side bays, window bands [(1.0, 3.0), (4.2, 6.2)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.25, 0.25, 0.27];
   eave 6.8 m, roof ridge 10.2 m, overall 10.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.0/5** (massing_roof 3.5, openings_bays 2.5, features 2.5, materials_color 3.5, footprint_fit 3). Identity: assumptive-nearest (score 30.0, 10.0m, 169.2m2).
Largest discrepancy: Brick gable 5-bay mass reads, but windows are cream blocks/triangles, pedimented portico is a slab, brick/wood ells missing, chimneys cream not brick.

Stage-5 changes, addressing that discrepancy first: pedimented portico on columns (was slab), brick + wood rear ells, brick chimneys, shutters, denticulated cornice, dark regular sash. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 f8244d93c6db16e065c4904035c12e7a) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
