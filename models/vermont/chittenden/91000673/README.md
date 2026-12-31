---
nrhp_ref: '91000673'
name: Burlington Montgomery Ward Building
state: vermont
county: Chittenden
city: Burlington
address: 52--54 Church St.
gers_id: e24992e6-e243-4952-b026-fe828b53c8da
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Storefront, signboard
  band, display windows, penthouse and chimney fix stage-3 shard-only front, no regression; still held:
  terra-cotta front/shaped parapet not distinguished from brick side walls, awning absent, windows X-shards.'
lon: -73.21225744
lat: 44.47887822
eave_height_m: 10.4
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000673.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000673.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000673
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Storefront, signboard
    band, display windows, penthouse and chimney fix stage-3 shard-only front, no regression; still held:
    terra-cotta front/shaped parapet not distinguished from brick side walls, awning absent, windows X-shards.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 2.5
  - 2.5
  - 3
footprint_problem: point-in but footprint split into overlapping fragments; modelled main fragment mass
sculpt: sculpt.py
anchor:
  lon: -73.21225744
  lat: 44.47887822
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000008cedff2d924d52c099dc836b493d464020dbe852924d52c09da1b8e34d3d46405c0aa3b4924d52c0f6a402dd4d3d4640818241889a4d52c044e6255a4d3d4640ed9458639a4d52c04021f1e1483d46408cedff2d924d52c099dc836b493d4640
  bbox:
  - -73.2125569
  - 44.4787867
  - -73.2120471
  - 44.4789395
publishable: false
---

# 91000673 — Burlington Montgomery Ward Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- Burlington Montgomery Ward Building, flat-roof brick side/rear walls, terra-cotta front, 3-bay storefront, signboard/awning (plain band), elevator penthouse NE, integral chimney SE, large display/upper windows.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen e24992e6 score 90.0, dist 0.0m, area 605m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 218fe19e (40, 0m), 9bfcfc97 (25, 15m). Anchor = footprint ring vertex-mean (-73.21225744, 44.47887822), never
the NRHP point ([-73.21229995499993, 44.47892841100003]). Identity: confident.
Footprint problem: point-in but footprint split into overlapping fragments; modelled main fragment mass.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 3°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 8 side bays, window bands [(0.7, 3.8), (4.8, 7.2), (8.0, 10.0)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.25, 0.25, 0.27];
   eave 10.4 m, roof ridge 11.4 m, overall 11.4 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.5/5** (massing_roof 3, openings_bays 2, features 2, materials_color 2.5, footprint_fit 3). Identity: confident (score 90.0, point-in, 605.1m2).
Largest discrepancy: Long flat brick block: terra-cotta front with shaped parapet, 3-bay storefront, signboard/awning and large display windows absent; cream shard windows only at one end.

Stage-5 changes, addressing that discrepancy first: terra-cotta front with pilasters and shaped parapet, 3-bay storefront with large display glass, signboard band and awning, regular upper windows on all sides (was corner shards). Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 cb31a6b1956d0e8efc4cbe970c77ec3a) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
