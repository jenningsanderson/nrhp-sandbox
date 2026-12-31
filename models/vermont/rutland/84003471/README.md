---
nrhp_ref: '84003471'
name: Clarendon Congregational Church
state: vermont
county: Rutland
city: Clarendon
address: Middle Rd.
gers_id: 627ef721-01c9-4f32-b6f5-ecf5590f390a
status: finished
held_reason: null
lon: -72.97062656666667
lat: 43.51854923333334
eave_height_m: 5.6
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003471.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003471.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003471
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
footprint_problem: parish hall (1955, noncontributing) behind church not modelled
sculpt: sculpt.py
anchor:
  lon: -72.97062656666667
  lat: 43.51854923333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f7d7e19e1d3e52c075b6364360c24540bbbc94151e3e52c0865d6ff662c2454072a59e05213e52c027e5a4e661c2454037be9b13203e52c0952309675cc2454050db2b981d3e52c0e230e24c5dc24540c7dd7b131e3e52c0644b451960c24540f7d7e19e1d3e52c075b6364360c24540
  bbox:
  - -72.9707655
  - 43.5184449
  - -72.9705563
  - 43.5186451
publishable: true
---

# 84003471 — Clarendon Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- 1824 Clarendon Congregational Church: Federal brick, slate gable roof, arcaded west facade, pedimented entrance pavilion twin fanlighted doorways, brick tower with clock face + 1881 broached spire/belfry, round-headed 20/20 and stained windows, 4-bay sides.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 627ef721 score 90.0, dist 0.0m, area 264m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: ddec36f9 (33, 7m), 238a83c2 (29, 11m). Anchor = footprint ring vertex-mean (-72.97062656666667, 43.51854923333334), never
the NRHP point ([-72.97067062599996, 43.51848008300004]). Identity: confident.
Footprint problem: parish hall (1955, noncontributing) behind church not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 104°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   4 front bays, 4 side bays, window bands [(1.2, 4.6)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.32, 0.34, 0.38];
   eave 5.6 m, roof ridge 9.5 m, overall 17.5 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-b.json`): **HELD, mean 3.3/5**
(massing_roof 3.5, openings_bays 3.0,
features 3.0, materials_color 3.5,
footprint_fit 3.5). Identity: confident (point-in, score 90.0).
Footprint problem: parish hall (1955, noncontributing) behind church not modelled.
Largest discrepancy: Brick nave with tower and broached spire gives the right silhouette, but the arcaded west facade with pedimented entrance pavilion and twin fanlighted doorways is absent, the tower has no clock face, and round-headed 20/20/stained windows are plain arch slabs on a wide 19.1x14.9 m rectangle.

Stage-5 changes, addressing that discrepancy first: Arcaded front facade built: four tall round-arch recess panels across the front, pedimented entrance pavilion projecting at the centre with twin fanlighted doorways, and a clock face (disc) on the tower front and side below the belfry; round-headed side windows kept regular and narrower with dark stained glazing against brick and marble trim.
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
