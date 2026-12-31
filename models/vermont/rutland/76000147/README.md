---
nrhp_ref: '76000147'
name: Longfellow School
state: vermont
county: Rutland
city: Rutland
address: 6 Church St.
gers_id: ab7a5067-5267-4a43-9d4f-97b1de87efbf
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Centre gable/octagonal
  bell tower, Richardsonian arch entrance, pavilions, quoins and chimneys are now on the front and fix
  stage-3 omissions, but they read small and jumbled on a 32.7x26.6 m merged block vs the documented 70x50
  ft (21.3x15.2 m) school; tall school bays remain sparse small arched windows and the oversize hipped
  roof still dominates.
lon: -72.9777995117647
lat: 43.60869187647059
eave_height_m: 8.6
total_height_m: 14.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000147.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000147.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000147
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Centre gable/octagonal
    bell tower, Richardsonian arch entrance, pavilions, quoins and chimneys are now on the front and fix
    stage-3 omissions, but they read small and jumbled on a 32.7x26.6 m merged block vs the documented
    70x50 ft (21.3x15.2 m) school; tall school bays remain sparse small arched windows and the oversize
    hipped roof still dominates.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 3.5
  - 2.5
footprint_problem: merged footprint includes side/rear pavilions; modelled as main block + pavilion rhythm
sculpt: sculpt.py
anchor:
  lon: -72.9777995117647
  lat: 43.60869187647059
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000120000009cd95317953e52c0218a6e62edcd4540d630e829973e52c0693c6c7deccd4540ad2704bc963e52c0a646e867eacd4540183a1b97963e52c03b2064b4e9cd4540a70b0cb4963e52c083e6cea7e9cd4540f5633843963e52c0b3b85a82e7cd45404e226706963e52c0b9eb5b9ce7cd454072cdd36f953e52c02c9908c0e4cd45404397265b933e52c079a6e1a5e5cd4540fc8ba031933e52c0f00a8edce4cd4540c8500427913e52c0555a35bee5cd4540fda8e1b6913e52c0367dd179e8cd4540da31bfe4903e52c000506ad4e8cd45403e6a5db4913e52c0d4d8b9c4eccd45406ed45460923e52c0163e117aeccd454032d010e9923e52c020b24813efcd45406667d13b953e52c039b29712eecd45409cd95317953e52c0218a6e62edcd4540
  bbox:
  - -72.9779763
  - 43.6085434
  - -72.9775936
  - 43.6088585
publishable: false
---

# 76000147 — Longfellow School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- 1890 Longfellow School: 2.5-story machine-pressed brick, 70x50 ft, broad hipped slate roof with deck, massive chimneys, marble quoins/water table, Richardsonian arch entrance, center gable with octagonal wood bell tower, hipped dormers, projecting side/rear pavilions.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen ab7a5067 score 103.7, dist 0.0m, area 722m2, named 'Longfellow Administration Building'; evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.55 'Longfellow Administration Building'"]. Rejected neighbours: 6ec0b043 (13, 27m), 04fe078c (11, 29m). Anchor = footprint ring vertex-mean (-72.9777995117647, 43.60869187647059), never
the NRHP point ([-72.97779749099993, 43.60882504500006]). Identity: confident.
Footprint problem: merged footprint includes side/rear pavilions; modelled as main block + pavilion rhythm.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 107°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   9 front bays, 5 side bays, window bands [(1.4, 3.6), (5.0, 7.2)].
3. Materials/refinement: brick texture, wall [0.52, 0.27, 0.21], roof [0.32, 0.34, 0.38];
   eave 8.6 m, roof ridge 12.8 m, overall 14.8 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-a.json`): **HELD, mean 1.9/5**
(massing_roof 2, openings_bays 2,
features 1.5, materials_color 1.5,
footprint_fit 2.5). Identity: confident (score 103.7, 0.0m, area 722.1m2, chosen 'Longfellow Administration Building').
Footprint problem: merged footprint includes side/rear pavilions; modelled as main block + pavilion rhythm.
Largest discrepancy: Oversize hipped roof on plain beige block: Richardsonian arch entrance, center gable with octagonal bell tower, hipped dormers, massive chimneys, marble quoins/water table and projecting pavilions absent/tiny; windows small arched and sparse vs tall school bays in photo.

Stage-5 changes, addressing that discrepancy first: Bell tower moved from the rear to the front centre (it was modelled on the back elevation) and rebuilt as the centre gable with octagonal tower, arched belfry openings and conical cap; Richardsonian arch entrance built under it with steps, projecting front pavilions with hip roofs, marble quoins/water table, massive brick chimneys, front dormers and tall regular arched sash; glazing darkened (accent was marble-white) and brick darkened.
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
