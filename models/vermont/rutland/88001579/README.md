---
nrhp_ref: '88001579'
name: Perkins, Arthur, House
state: vermont
county: Rutland
city: Rutland
address: 242 S. Main St.
gers_id: 9c28c444-ff74-4911-bf6f-0679cbe87f03
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Cross-gable with
  sunburst screen, bracketed flared eaves, concrete quoins/water table and triplet Tuscan porch columns
  fix stage-3 features against brick/green slate; still held because the roof remains one long plain gable
  over a 23.1x11.5 m rectangle, cross-gable reads small, and side window rhythm is sparse vs the 2x6-bay
  photo facade.
lon: -72.968683525
lat: 43.59165805
eave_height_m: 7.0
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001579.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001579.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001579
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Cross-gable with
    sunburst screen, bracketed flared eaves, concrete quoins/water table and triplet Tuscan porch columns
    fix stage-3 features against brick/green slate; still held because the roof remains one long plain
    gable over a 23.1x11.5 m rectangle, cross-gable reads small, and side window rhythm is sparse vs the
    2x6-bay photo facade.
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
footprint_problem: tool shed/greenhouse/summerhouse separate, not modelled
sculpt: sculpt.py
anchor:
  lon: -72.968683525
  lat: 43.59165805
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a8c30ab7fc3d52c0752ed681bdcb4540dc51f75c013e52c07c4d6ac3bccb4540b8921d1b013e52c0d1fb1065b9cb45404f649c75fc3d52c0cadc7c23bacb4540a8c30ab7fc3d52c0752ed681bdcb4540
  bbox:
  - -72.9688332
  - 43.5915953
  - -72.9685339
  - 43.5917208
publishable: false
---

# 88001579 — Perkins, Arthur, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- Arthur Perkins House: 2.5-story 2x6-bay brick Colonial Revival/Queen Anne, precast/poured concrete quoins/water table/porches, cross-gable green slate roof, bracketed flared eaves, massive central chimney, full-width concrete porch triplet Tuscan columns, 3-sided bay window, sunburst gable screens.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 9c28c444 score 34.0, dist 6.0m, area 265m2; evidence ['dist 6.0m']. Rejected neighbours: 2c784169 (7, 33m), 6f872d3e (6, 34m). Anchor = footprint ring vertex-mean (-72.968683525, 43.59165805), never
the NRHP point ([-72.96846250799996, 43.59164233600006]). Identity: matched (score>=34).
Footprint problem: tool shed/greenhouse/summerhouse separate, not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 6°,
   front facade W side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   2 front bays, 6 side bays, window bands [(1.1, 3.2), (4.4, 6.4)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.3, 0.42, 0.34];
   eave 7.0 m, roof ridge 11.2 m, overall 11.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-b.json`): **HELD, mean 3.1/5**
(massing_roof 3.0, openings_bays 3.0,
features 3.0, materials_color 3.5,
footprint_fit 3.0). Identity: matched (score 34.0, 6.0m).
Footprint problem: tool shed/greenhouse/summerhouse separate, not modelled.
Largest discrepancy: Full-width porch, bay window, brick and green slate are present, but the cross-gable roof is a single plain gable with generic dormers, flared bracketed eaves, concrete quoins/water table, triplet Tuscan porch columns and sunburst gable screens are absent, on a 23.1x11.5 m rectangle.

Stage-5 changes, addressing that discrepancy first: Cross-gable built over the front bay with a sunburst gable screen (disc with radiating trim strips) replacing the generic dormers; flared bracketed eaves shown with dentil brackets and a projecting eave band on all elevations, precast-concrete quoins stacked at the front corners and concrete water table in trim, and triplet Tuscan columns added at the full-width front porch; dark glazing against brick and green slate.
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
