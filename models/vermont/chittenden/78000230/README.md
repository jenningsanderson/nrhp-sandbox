---
nrhp_ref: '78000230'
name: Chittenden, Martin, House
state: vermont
county: Chittenden
city: Jericho
address: W of Jericho on VT 117
gers_id: 42f61eee-b4d0-4588-827a-5d255aa9ea0e
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; 2.5-story brick
  Federal mass, paired chimneys, ell and shuttered bays fix stage-3 barn-like block, no regression; still
  held: Palladian centre window and pedimented gables do not read, front door is a messy fragment, merged
  farm outline.'
lon: -73.0196829
lat: 44.45768778571429
eave_height_m: 7.0
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000230.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000230.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000230
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; 2.5-story brick
    Federal mass, paired chimneys, ell and shuttered bays fix stage-3 barn-like block, no regression;
    still held: Palladian centre window and pedimented gables do not read, front door is a messy fragment,
    merged farm outline.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.5
  - 3.5
  - 2.5
footprint_problem: point-in but outline 635m2 merged house+ell/farm buildings; modelled main house mass
  within merged outline
sculpt: sculpt.py
anchor:
  lon: -73.0196829
  lat: 44.45768778571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000003f9c76e73f4152c029232e008d3a46407acecc823f4152c0bb9c1210933a46401a5eff64424152c07f6abc74933a46400ecaea0c424152c017d522a2983a464032d417f8404152c0d6e59480983a4640682f91c1404152c0994baab69b3a4640b330fac0444152c06f8445459c3a464095174ff3444152c0ed0dbe30993a464042d774f3434152c0ac1e300f993a46406c843419444152c0543bc3d4963a4640ef7cf5a7434152c0b343fcc3963a46401353d8fb434152c06e3315e2913a4640bb6f6bc1414152c04a5d328e913a46400ecaea0c424152c0ac014a438d3a46403f9c76e73f4152c029232e008d3a4640
  bbox:
  - -73.0198334
  - 44.457428
  - -73.0195014
  - 44.457894
publishable: false
---

# 78000230 — Chittenden, Martin, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- 1790s Martin Chittenden House, 2.5-story brick Federal 5x3 bays, Flemish bond front, Palladian center window 2nd story, 2 interior chimneys, 12/12 sash granite splayed lintels, pedimented gable ends, ells.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 42f61eee score 90.0, dist 0.0m, area 635m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 2f9fd2ad (0, 279m), f59300d6 (0, 176m). Anchor = footprint ring vertex-mean (-73.0196829, 44.45768778571429), never
the NRHP point ([-73.01975282199999, 44.45774871800006]). Identity: confident.
Footprint problem: point-in but outline 635m2 merged house+ell/farm buildings; modelled main house mass within merged outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 101°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 3 side bays, window bands [(1.0, 3.0), (4.2, 6.4)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.25, 0.25, 0.27];
   eave 7.0 m, roof ridge 10.6 m, overall 10.6 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.1/5** (massing_roof 2, openings_bays 2, features 1.5, materials_color 3, footprint_fit 2). Identity: confident (score 90.0, point-in, 634.9m2).
Largest discrepancy: Long low barn-like brick block loses 2.5-story 5x3-bay Federal house: Palladian center window, paired interior chimneys, shutters, granite lintels, pedimented gables and ells absent; windows slits.

Stage-5 changes, addressing that discrepancy first: documented 5x3 Federal house inside merged outline (was barn-like block): Palladian centre window, paired interior brick chimneys, shutters, granite-trim lintels, pediment gable discs, rear ell. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 faa7ebbdd39653a9e92e03aaccb1cb13) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
