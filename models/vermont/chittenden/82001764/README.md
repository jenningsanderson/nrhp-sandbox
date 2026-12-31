---
nrhp_ref: '82001764'
name: Wells-Jackson Carriage House Complex
state: vermont
county: Chittenden
city: Burlington
address: 192-194 Jackson Court and 370 Maple St.
gers_id: 9d5e2d19-6b7e-4215-a08c-7a61cd92b154
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Carriage-house
  arched opening, gambrel/dormer masses fix stage-3 single block/floating fragment, no regression; still
  held: coachman''s house not distinguished (all brown, white clapboard lost), dormers/arch coarse, complex
  identity assumptive.'
lon: -73.2042846625
lat: 44.4750144375
eave_height_m: 5.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001764.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001764.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001764
quality:
  verdict: HELD
  score: 2.6
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Carriage-house
    arched opening, gambrel/dormer masses fix stage-3 single block/floating fragment, no regression; still
    held: coachman''s house not distinguished (all brown, white clapboard lost), dormers/arch coarse,
    complex identity assumptive.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 2.5
  - 2.5
  - 2.5
footprint_problem: assumptive nearest 6.5m in complex; modelled one main carriage-house block, coachman's
  house separate footprint not modelled
sculpt: sculpt.py
anchor:
  lon: -73.2042846625
  lat: 44.4750144375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003ec681fc114d52c061e8c715cd3c46405622f543114d52c044a10a24cd3c4640dfd7ed58114d52c07205ca5ccf3c4640d7ace930154d52c0492af812cf3c46405a18d819154d52c00e6036a6cc3c4640ead8f797134d52c0d3d1bbc2cc3c4640af1c6b90134d52c0c7b370fecb3c4640d98a47f3114d52c0df23511ecc3c46403ec681fc114d52c061e8c715cd3c4640
  bbox:
  - -73.2044184
  - 44.4749754
  - -73.2041788
  - 44.4750782
publishable: false
---

# 82001764 — Wells-Jackson Carriage House Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- Wells-Jackson Carriage House Complex, carriage house wings + coachman's house 192 Jackson Ct 2.5-story gambrel shingle/clapboard dormers; stable/carriage openings, slate/shingle roofs.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 9d5e2d19 score 33.5, dist 6.5m, area 172m2; evidence ['dist 6.5m']. Rejected neighbours: dc81ceaf (31, 9m), 14ab1a27 (28, 12m). Anchor = footprint ring vertex-mean (-73.2042846625, 44.4750144375), never
the NRHP point ([-73.20437502599998, 44.474933057000044]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive nearest 6.5m in complex; modelled one main carriage-house block, coachman's house separate footprint not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 3°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   4 front bays, 3 side bays, window bands [(0.8, 3.0), (3.8, 5.2)].
3. Materials/refinement: shingle texture, wall [0.45, 0.34, 0.26], roof [0.25, 0.25, 0.27];
   eave 5.4 m, roof ridge 9.6 m, overall 9.6 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.3/5** (massing_roof 2.5, openings_bays 2, features 2, materials_color 2.5, footprint_fit 2.5). Identity: assumptive-nearest (score 33.5, 6.5m, 171.9m2).
Largest discrepancy: Single brown gambrel-ish block: coachman's house absent entirely, carriage-house arched opening/fanlight absent, dormers are shards and a fragment floats above roof.

Stage-5 changes, addressing that discrepancy first: coachman's house added beside carriage house, arched carriage opening with fanlight, gambrel roofs with regular dormers (no floating fragments), dark sash. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 95b8aa6b031416b999adecaebcada0fa) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
