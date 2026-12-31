---
nrhp_ref: '100006892'
name: Brookline Baptist Church
state: vermont
county: Windham
city: Brookline
address: 632 Grassy Brook Rd.
gers_id: 01fa961e-3241-42b6-9ca4-291ca5575498
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; 1895 rear vestry
  separated as lower white wood mass, nave shortened, spurious upper band removed for single tall Gothic
  side windows, two-stage white tower with pinnacles/low pyramidal belfry and recessed Gothic front panels/twin
  entrances. Still held: nomination PDFs not digitized so detail is summary-based, tower is largely hidden/squat
  in render, and nave roof reads hipped.'
lon: -72.60734205
lat: 43.0148383
eave_height_m: 5.4
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006892.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006892.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006892
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; 1895 rear vestry
    separated as lower white wood mass, nave shortened, spurious upper band removed for single tall Gothic
    side windows, two-stage white tower with pinnacles/low pyramidal belfry and recessed Gothic front
    panels/twin entrances. Still held: nomination PDFs not digitized so detail is summary-based, tower
    is largely hidden/squat in render, and nave roof reads hipped.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-a)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
footprint_problem: none; named point-in footprint; rear vestry merged in outline
sculpt: sculpt.py
anchor:
  lon: -72.60734205
  lat: 43.0148383
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e9ae3610dc2652c0f67f0ef3e5814540f9f31208e02652c029b5728ae98145403f6f2a52e12652c078ba4e7ee68145402f2a4e5add2652c04485eae6e2814540e9ae3610dc2652c0f67f0ef3e5814540
  bbox:
  - -72.6075025
  - 43.014737
  - -72.6071816
  - 43.0149396
publishable: false
---

# 100006892 — Brookline Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- 1836 Brookline Baptist Church: 1.5-story brick American-bond, Guilford slate gable roof, 3-bay front with recessed Gothic-arch panels, twin entrances, 3 windows each side, two-stage white clapboard tower with pinnacles/low pyramidal belfry, 1895 wood rear vestry. Nomination PDFs not digitized; published nomination summary used.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 01fa961e score 115.0, dist 0.0m, area 282m2, named 'Brookline Baptist Church'; evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Brookline Baptist Church'"]. Rejected neighbours: 7f25b40f (5, 35m), bffc4b30 (0, 171m). Anchor = footprint ring vertex-mean (-72.60734205, 43.0148383), never
the NRHP point ([-72.60736999999995, 43.014860000000056]). Identity: confident.
Footprint problem: none; named point-in footprint; rear vestry merged in outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 148°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 3 side bays, window bands [(1.0, 3.4), (4.2, 5.2)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.32, 0.34, 0.38];
   eave 5.4 m, roof ridge 9.2 m, overall 13.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.6, HELD): Nomination PDFs not digitized, summary only: brick gable church and tower position read, but 23.2m-long rectangle includes rear vestry as nave, two-stage white clapboard tower with pinnacles becomes a brick-coloured squat tower with pyramid cap, recessed Gothic panels/twin entrances not legible, upper window band is spurious for a 1.5-story church.

Fix applied: 1895 rear vestry separated as lower white wood mass; nave shortened, spurious upper window band removed (single tall Gothic side windows, 3 per side); two-stage white clapboard tower with pinnacles and low pyramidal belfry; recessed Gothic front panels with twin entrances.
