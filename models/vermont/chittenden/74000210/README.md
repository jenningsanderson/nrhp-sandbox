---
nrhp_ref: '74000210'
name: Winooski Block
state: vermont
county: Chittenden
city: Winooski
address: E. Allen and Main Sts.
gers_id: 819cca43-5e9f-4f59-90c6-9a22a63c7de1
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Dense regular bays
  on front/sides, storefronts and cornice band fix stage-3 irregular stripes/blank side, no regression;
  still held: raised central arch/lettering is a tiny roof-edge slab, bracketed cornice and cast-iron
  caps do not read, glazing is X-shards.'
lon: -73.18595566666666
lat: 44.4915849
eave_height_m: 10.2
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000210.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000210.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000210
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 4
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Dense regular
    bays on front/sides, storefronts and cornice band fix stage-3 irregular stripes/blank side, no regression;
    still held: raised central arch/lettering is a tiny roof-edge slab, bracketed cornice and cast-iron
    caps do not read, glazing is X-shards.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.5
  - 3.5
  - 4
footprint_problem: none; named footprint 0.5m from point
sculpt: sculpt.py
anchor:
  lon: -73.18595566666666
  lat: 44.4915849
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000045d61a4aed4b52c01e9727c6e83e46408cbe8234e34b52c06bbea5f7e83e4640279a513de34b52c045f0bf95ec3e46400f588341e34b52c0923f1878ee3e4640a9eb9adae34b52c03f41bd74ee3e464092cf8657ed4b52c0b058c345ee3e464045d61a4aed4b52c01e9727c6e83e4640
  bbox:
  - -73.1863612
  - 44.4914787
  - -73.1857425
  - 44.4916525
publishable: false
---

# 74000210 — Winooski Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- 1867 Winooski Block, 3-story brick common bond, 18 bays front x 6 deep, flat roof, bracketed wood cornice raised central arch with lettering (plain band), cast-iron window caps/sills, storefronts.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 819cca43 score 64.5, dist 0.5m, area 913m2, named 'Winooski Block'; evidence ['dist 0.5m', "name-sim 1.00 'Winooski Block'"]. Rejected neighbours: 3c8696fa (32, 8m), 7cbb2715 (28, 12m). Anchor = footprint ring vertex-mean (-73.18595566666666, 44.4915849), never
the NRHP point ([-73.18587748199997, 44.49165573000005]). Identity: confident.
Footprint problem: none; named footprint 0.5m from point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 1°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   18 front bays, 6 side bays, window bands [(0.7, 3.6), (4.6, 7.0), (7.8, 9.8)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.25, 0.25, 0.27];
   eave 10.2 m, roof ridge 11.2 m, overall 11.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.1/5** (massing_roof 3.5, openings_bays 2.5, features 2, materials_color 3.5, footprint_fit 4). Identity: confident (score 64.5, 0.5m, 913.0m2).
Largest discrepancy: Long 3-story brick flat-roof block reads, but 18-bay front is irregular cream vertical stripes, side blank; bracketed cornice, raised central arch/lettering, cast-iron caps and storefronts absent.

Stage-5 changes, addressing that discrepancy first: regular 18-bay front (dark sash, cast-iron-trim frames) on all elevations incl. sides, bracketed cornice, raised central arch with plain lettering band, 9 storefronts at grade. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 c4473715b032254cb6b2b179c6ce86af) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
