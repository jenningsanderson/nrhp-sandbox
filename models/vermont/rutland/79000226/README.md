---
nrhp_ref: '79000226'
name: Crowley Cheese Factory
state: vermont
county: Rutland
city: Healdville
address: SW of Healdville on Healdville Rd.
gers_id: bb781d58-5abd-4e47-a7a4-5db7c837368b
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Lower shed/ell wing
  is now genuinely partitioned from the main block and stacked loading doors, hoisting boom and dock read,
  with regular side sash and no regression; still held because the main block keeps the merged outline's
  ~12.5 m width vs the documented 30x40 ft (9.1x12.2 m) factory and side/wing openings are sparse.
lon: -72.78664906666667
lat: 43.424136466666674
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000226.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000226.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000226
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Lower shed/ell
    wing is now genuinely partitioned from the main block and stacked loading doors, hoisting boom and
    dock read, with regular side sash and no regression; still held because the main block keeps the merged
    outline's ~12.5 m width vs the documented 30x40 ft (9.1x12.2 m) factory and side/wing openings are
    sparse.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 3.0
footprint_problem: named footprint; shed wing/ell merged in outline
sculpt: sculpt.py
anchor:
  lon: -72.78664906666667
  lat: 43.424136466666674
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000075d8333a563252c08c9e5be84ab64540447c71f3573252c0494739984db645402be917db5a3252c09f3d97a949b64540fcdde0b0593252c088a5dcd847b64540bb50af4a583252c09333b9bd49b645401bb8a8bb573252c0ed2296de48b6454075d8333a563252c08c9e5be84ab64540
  bbox:
  - -72.7867954
  - 43.4240676
  - -72.7865129
  - 43.424243
publishable: false
---

# 79000226 — Crowley Cheese Factory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- 1881-82 Crowley Cheese Factory: wood-frame clapboard 30x40 ft, gable roof, center chimney, 3-bay south gable front 2.5 stories, vertical succession of three loading doorways under hoisting boom, loading dock, 1-story shed wing east, ell west, 6/6 sash.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen bb781d58 score 36.9, dist 22.5m, area 206m2, named 'Crowley Cheese'; evidence ['dist 22.5m', "name-sim 0.78 'Crowley Cheese'"]. Rejected neighbours: 72e195de (0, 239m), aeebb9f7 (0, 222m). Anchor = footprint ring vertex-mean (-72.78664906666667, 43.424136466666674), never
the NRHP point ([-72.78642916899997, 43.42394152900005]). Identity: confident.
Footprint problem: named footprint; shed wing/ell merged in outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 43°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 4 side bays, window bands [(1.0, 2.8), (4.0, 5.8)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.25, 0.25, 0.27];
   eave 6.4 m, roof ridge 9.8 m, overall 9.8 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-b.json`): **HELD, mean 2.9/5**
(massing_roof 2.5, openings_bays 3.0,
features 3.0, materials_color 3.5,
footprint_fit 2.5). Identity: confident (score 36.9, 22.5m).
Footprint problem: named footprint; shed wing/ell merged in outline.
Largest discrepancy: Stacked loading doors and hoisting boom are coded, but shed wing/ell are merged into one 19.6x12.5 m block vs the documented 30x40 ft (9.1x12.2 m) factory, so massing reads as a large barn; loading dock absent, wing/ell not partitioned, and 6/6 sash are sparse small openings on the render elevations.

Stage-5 changes, addressing that discrepancy first: Factory massing partitioned: documented main block (east 12.2 m of the merged outline, full 2.5-story gable with stacked loading doors and hoisting boom on the gable front) separated from a lower west shed/ell wing with its own lower gable roof and partition strip; loading dock platform with posts added at the front, side fenestration confined to the main block's four regular 6/6 bays.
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
