---
nrhp_ref: '83003221'
name: West Rutland Town Hall
state: vermont
county: Rutland
city: West Rutland
address: Main and Marble Sts.
gers_id: 50ab1d98-b3e4-4cfc-b261-916bfc55e30b
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Projecting gabled
  pavilion with Palladian window, columned porch/steps, stamped-metal entablature, finials and high marble
  foundation fix the stage-3 largest discrepancy, 6-bay sides restored with no regression; still held
  just below the bar because the 30.8x16.2 m hip block remains oversize/plain on side/rear elevations
  and blue-marble trim reads as generic trim.
lon: -73.04847625
lat: 43.5949859
eave_height_m: 8.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003221.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003221.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003221
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Projecting gabled
    pavilion with Palladian window, columned porch/steps, stamped-metal entablature, finials and high
    marble foundation fix the stage-3 largest discrepancy, 6-bay sides restored with no regression; still
    held just below the bar because the 30.8x16.2 m hip block remains oversize/plain on side/rear elevations
    and blue-marble trim reads as generic trim.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
footprint_problem: none
sculpt: sculpt.py
anchor:
  lon: -73.04847625
  lat: 43.5949859
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000095fc3ed2164352c093f0733227cc4540ce8f1a6e1b4352c0dda3ed4e2dcc4540683403a61d4352c0322482cc29cc45402fa1270a194352c0e87008b023cc454095fc3ed2164352c093f0733227cc4540
  bbox:
  - -73.0486846
  - 43.5948391
  - -73.0482679
  - 43.5951327
publishable: false
---

# 83003221 — West Rutland Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- 1908 West Rutland Town Hall: Colonial Revival 2-story hip-roofed brick, blue marble trim, high rock-faced marble foundation/water table, stamped-metal entablature, slate roof with finials, gabled pavilion + columned entrance porch + Palladian window on 3-bay southeast facade, 6-bay side elevations.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 50ab1d98 score 115.0, dist 0.0m, area 497m2, named 'West Rutland Town Hall'; evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'West Rutland Town Hall'"]. Rejected neighbours: b5ca6ab3 (20, 20m), 6604ea49 (16, 47m). Anchor = footprint ring vertex-mean (-73.04847625, 43.5949859), never
the NRHP point ([-73.04850185399994, 43.59501731000006]). Identity: confident.
Footprint problem: none.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 138°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 6 side bays, window bands [(1.6, 4.0), (5.2, 7.4)].
3. Materials/refinement: brick texture, wall [0.52, 0.27, 0.21], roof [0.32, 0.34, 0.38];
   eave 8.2 m, roof ridge 12.4 m, overall 12.4 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-b.json`): **HELD, mean 3.0/5**
(massing_roof 3.0, openings_bays 3.0,
features 2.5, materials_color 3.5,
footprint_fit 3.0). Identity: confident (point-in, score 115.0).
Footprint problem: none.
Largest discrepancy: Hip-roofed brick block is 30.8x16.2 m in bounds with a generic porch: the gabled entrance pavilion, Palladian window, stamped-metal entablature, slate-roof finials and high rock-faced marble foundation of the 3-bay southeast facade are absent/plain bands, and 6-bay side windows are tall dark slabs.

Stage-5 changes, addressing that discrepancy first: Gabled entrance pavilion built on the three-bay southeast (front) facade: projecting pavilion with its own gable roof, Palladian window (central arch with flanking sash), columned entrance porch and steps, replacing the generic porch slab; stamped-metal entablature shown as double trim band with dentil brackets, slate-roof finials at the hip ridge ends, and a high rock-faced marble foundation/water table in trim; six-bay side elevations restored by the bay-count fix with regular narrower sash.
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
