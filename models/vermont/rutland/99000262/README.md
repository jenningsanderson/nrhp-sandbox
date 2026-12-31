---
nrhp_ref: '99000262'
name: East Clarendon Railroad Station
state: vermont
county: Rutland
city: Clarendon
address: VT 103 and East Rd.
gers_id: 8539a58e-ef73-41e2-8621-8ad28a226457
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Deep eaves with
  triangular outriggers, deck, partitioned 1996 hip wings, agent's-office bay sash and chimney removal
  fix stage-3 features with no massing regression; still held because wings/deck are overlays inside the
  15.5x8.2 m bounds, beadboard/6/9 sash are plain slabs, and openings are sparse. Photo 1 in cache is
  truncated, judged on nomination text/evidence and stage-3 comparison.
lon: -72.9328903
lat: 43.526250825
eave_height_m: 3.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000262.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000262.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000262
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Deep eaves with
    triangular outriggers, deck, partitioned 1996 hip wings, agent's-office bay sash and chimney removal
    fix stage-3 features with no massing regression; still held because wings/deck are overlays inside
    the 15.5x8.2 m bounds, beadboard/6/9 sash are plain slabs, and openings are sparse. Photo 1 in cache
    is truncated, judged on nomination text/evidence and stage-3 comparison.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
footprint_problem: 1996 wings/deck inside footprint outline
sculpt: sculpt.py
anchor:
  lon: -72.9328903
  lat: 43.526250825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001b7b9ba3b33b52c03de477e459c345401b7b9ba3b33b52c02f9adf7a5ec345409d256d4fb53b52c02f9adf7a5ec345409d256d4fb53b52c0d2a34ee559c345401b7b9ba3b33b52c03de477e459c34540
  bbox:
  - -72.9329413
  - 43.5261808
  - -72.9328393
  - 43.5263208
publishable: false
---

# 99000262 — East Clarendon Railroad Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- East Clarendon Railroad Station: one-story 4x1-bay wood-frame, slate hip roof longitudinal ridge, heavy triangular outriggers/deep eaves, clapboard/beadboard walls, 6/9 sash, three-sided agent's office bay east flanked by 1996 hip wings, deck west/north; moved 1953.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 8539a58e score 36.3, dist 3.7m, area 128m2; evidence ['dist 3.7m']. Rejected neighbours: eab4812b (0, 193m), 790ce044 (0, 282m). Anchor = footprint ring vertex-mean (-72.9328903, 43.526250825), never
the NRHP point ([-72.93279475699995, 43.526175128000034]). Identity: matched (score>=34).
Footprint problem: 1996 wings/deck inside footprint outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 90°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   4 front bays, 1 side bays, window bands [(1.1, 3.1)].
3. Materials/refinement: clapboard texture, wall [0.9, 0.86, 0.76], roof [0.32, 0.34, 0.38];
   eave 3.8 m, roof ridge 6.4 m, overall 6.4 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-b.json`): **HELD, mean 3.1/5**
(massing_roof 3.5, openings_bays 3.0,
features 2.5, materials_color 3.5,
footprint_fit 3.0). Identity: matched (score 36.3, 3.7m).
Footprint problem: 1996 wings/deck inside footprint outline.
Largest discrepancy: Long low hip-roofed station mass and agent's-office bay read correctly, but deep eaves on heavy triangular outriggers, beadboard walls, deck and 1996 hip wings are absent/unpartitioned inside the 15.5x8.2 m bounds, and a generic chimney is added; 6/9 sash are plain slabs.

Stage-5 changes, addressing that discrepancy first: Deep eaves built out with a projecting eave slab and heavy triangular outrigger brackets under the eave on all elevations; deck platform with rail along the front and west end, 1996 hip wings partitioned at both ends with lower hip roofs and partition strips, agent's-office bay given side sash, invented chimney removed, and regular narrower 6/9 sash with meeting-rail strips.
Generic fenestration regression also fixed where present: documented
front/side bay counts restored (they were swapped on E/W fronts), a single
centre door instead of twin generic doors on even-bay fronts, and regular
narrower sash. Clean final `sculpt.py` (no stage parameter, no superseded
geometry); `candidate.gltf` == `rounds/stage-5.gltf`, package rebuilt with
`build-sculpting-package`. Regression/detail pass vs stage 3: rendered
stage-5 candidate compared with the stage-3 render and nomination
text/photos; overlay roofs that produced a jumbled silhouette were removed
where they appeared, no unevidenced signature detail added, regular
window/bay rhythm retained. **Verdict pending independent re-judge;
stage-3 scores above kept, no new score claimed, status remains held.**
Full judge record in `JUDGE.md`.
