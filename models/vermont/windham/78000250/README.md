---
nrhp_ref: '78000250'
name: Harris, William, House
state: vermont
county: Windham
city: Brattleboro
address: 140 Western Ave.
gers_id: 1c7db2c7-c1a4-43b6-b9c8-fa17a0b066c1
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Cape cut to documented
  41ft length with screened porch/picture window on south gable as separate lower mass, asymmetrical sash
  rhythm, pedimented entry on columns and large central chimney. Still held: long side wall is largely
  blank, sash are sparse/oversized, screened porch is not legible in render, and footprint is reassigned
  by size.'
lon: -72.58764102142858
lat: 42.85031083571429
eave_height_m: 3.8
total_height_m: 7.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000250.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000250.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000250
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Cape cut to documented
    41ft length with screened porch/picture window on south gable as separate lower mass, asymmetrical
    sash rhythm, pedimented entry on columns and large central chimney. Still held: long side wall is
    largely blank, sash are sparse/oversized, screened porch is not legible in render, and footprint is
    reassigned by size.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-a)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
footprint_problem: 'reassigned by size: nearest 52m2 is fragment; chosen 95m2/14.5x8.4m footprint 24m
  east matches 41x31ft'
sculpt: sculpt.py
anchor:
  lon: -72.58764102142858
  lat: 42.85031083571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000016b2a9a99b2552c0c75a8d36d86c454016b2a9a99b2552c0618fe44dd96c4540860b2f779c2552c0cccf0d4dd96c4540bcabc3769c2552c0329bb635d86c4540f1a77cbe9c2552c0329bb635d86c4540274811be9c2552c0bce6559dd56c454068f283a99c2552c0bce6559dd56c454068f283a99c2552c0da75cafed46c45408dce9e709b2552c0da75cafed46c45408dce9e709b2552c051a62c9ed56c45404bf619619b2552c051a62c9ed56c4540165685619b2552c0c8bce9f1d66c454022043f059b2552c0c8bce9f1d66c454022043f059b2552c0c75a8d36d86c454016b2a9a99b2552c0c75a8d36d86c4540
  bbox:
  - -72.5876919
  - 42.8502501
  - -72.5875867
  - 42.8503816
publishable: false
---

# 78000250 — Harris, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- 1768 William Harris/Joseph Caruso Cape Cod house 41x31ft 1.5-story post-and-beam clapboard, asphalt gable roof, central chimney, 8/12 and 12/12 sash asymmetrical, pedimented entry, screened porch/picture window south gable.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 1c7db2c7 score 15.7, dist 24.3m, area 95m2; evidence ['dist 24.3m']. Rejected neighbours: 5e237ddb (30, 10m), 64c79658 (0, 244m). Anchor = footprint ring vertex-mean (-72.58764102142858, 42.85031083571429), never
the NRHP point ([-72.58796829499994, 42.85018007700006]). Identity: reassigned (see footprint problem).
Footprint problem: reassigned by size: nearest 52m2 is fragment; chosen 95m2/14.5x8.4m footprint 24m east matches 41x31ft.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 90°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 3 side bays, window bands [(1.0, 2.7)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.25, 0.25, 0.27];
   eave 3.8 m, roof ridge 6.8 m, overall 6.8 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.8, HELD): Cape massing, steep gable, central chimney and entry porch read against photo 1, but 14.5x8.6m rectangle is 1.32x footprint and longer than documented 41x31ft, asymmetrical 8/12 and 12/12 sash rhythm and pedimented entry are generic, screened porch/picture window on south gable absent; reassigned footprint.

Fix applied: Cape cut to documented 41ft length; screened porch with picture window on the south gable end as separate lower mass; asymmetrical sash rhythm (varied widths/positions), pedimented entry on columns, large central chimney.
