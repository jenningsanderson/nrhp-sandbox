---
nrhp_ref: '82001701'
name: Robinson, Daniel Webster, House
state: vermont
county: Chittenden
city: Burlington
address: 384 and 388 Main St.
gers_id: 7002988d-6b8d-4cd6-a6bb-9060d17901f8
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Corner turret,
  porte-cochere/piazza slabs and shingle-brown mass fix stage-3 roof-spike turret, no regression; still
  held: arched porte-cochere opening absent, gambrel rear ell indistinct, windows sparse shards.'
lon: -73.20371736923077
lat: 44.476546976923075
eave_height_m: 8.6
total_height_m: 13.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001701.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001701.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001701
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Corner turret,
    porte-cochere/piazza slabs and shingle-brown mass fix stage-3 roof-spike turret, no regression; still
    held: arched porte-cochere opening absent, gambrel rear ell indistinct, windows sparse shards.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2
  - 2.5
  - 3.5
  - 3.5
footprint_problem: none; point-in footprint, ell merged
sculpt: sculpt.py
anchor:
  lon: -73.20371736923077
  lat: 44.476546976923075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000ba313d61094d52c064496f6e023d4640bf750f1a0b4d52c0ff0d3565023d4640a11749160b4d52c0d0bde204013d4640faa4c97b0b4d52c0117f5e02013d4640a18a76700b4d52c096cb46e7fc3c46408f7e45c80a4d52c07f8978ebfc3c4640d8d7bad4084d52c00d4460f6fc3c46406176aad7084d52c0138bcee8fd3c4640c6b4801a084d52c0fb4800edfd3c4640ae72b21e084d52c0a13f7e80ff3c4640f01989d0084d52c0b9814c7cff3c464079b878d3084d52c02304f577003d46407254c95b094d52c0d0059a74003d4640ba313d61094d52c064496f6e023d4640
  bbox:
  - -73.2038259
  - 44.476468
  - -73.2036196
  - 44.4766367
publishable: false
---

# 82001701 — Robinson, Daniel Webster, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- 1885/6 Daniel Webster Robinson House, Peabody & Stearns Shingle Style, 3-story main block + gambrel rear ell, piazza/porte-cochere front ends, corner turret, cedar shingle walls/roof, carriage house separate.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 7002988d score 90.0, dist 0.0m, area 230m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 598b5193 (16, 24m), 8051725b (7, 33m). Anchor = footprint ring vertex-mean (-73.20371736923077, 44.476546976923075), never
the NRHP point ([-73.20369700899994, 44.47654286300008]). Identity: confident.
Footprint problem: none; point-in footprint, ell merged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 91°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   4 front bays, 4 side bays, window bands [(1.0, 3.2), (4.4, 6.8), (7.8, 9.0)].
3. Materials/refinement: shingle texture, wall [0.45, 0.34, 0.26], roof [0.45, 0.34, 0.26];
   eave 9.2 m, roof ridge 13.4 m, overall 14.4 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.6/5** (massing_roof 2, openings_bays 2.5, features 2, materials_color 3, footprint_fit 3.5). Identity: confident (score 90.0, point-in, 230.3m2).
Largest discrepancy: Brown hip-ish box: corner turret is a roof spike, gambrel rear ell, arched porte-cochere and piazza absent; windows generic cream rectangles, shingle texture lost.

Stage-5 changes, addressing that discrepancy first: corner turret with conical cap (was roof spike), gambrel rear ell, piazza and porte-cochere; regular dark sash in shingle walls. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 968c3794da1136c8df3f63280213b7ec) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
