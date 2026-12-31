---
nrhp_ref: '14000133'
name: Watkins School
state: vermont
county: Rutland
city: Rutland
address: 26 Watkins Ave.
gers_id: d5ed89e7-5e62-4848-8c18-d3de738f517b
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; REGRESSION vs stage
  3: projecting pavilion overlays cover/jumble the arched window arcades that read at stage 3, leaving
  sparse arched windows, a still-blank side elevation and awkward hip-roofed pavilion blocks; marble bands/columned
  entries and brick/marble colours improve, but the 3x10-bay Colonial Revival school rhythm is worse,
  not better.'
lon: -72.99510881666667
lat: 43.609286266666665
eave_height_m: 7.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000133.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000133.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000133
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; REGRESSION vs
    stage 3: projecting pavilion overlays cover/jumble the arched window arcades that read at stage 3,
    leaving sparse arched windows, a still-blank side elevation and awkward hip-roofed pavilion blocks;
    marble bands/columned entries and brick/marble colours improve, but the 3x10-bay Colonial Revival
    school rhythm is worse, not better.'
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 3.5
  - 3.0
footprint_problem: none
sculpt: sculpt.py
anchor:
  lon: -72.99510881666667
  lat: 43.609286266666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006bcbca40af3f52c08b09206bfccd45408f8d40bcae3f52c01ac40776fccd4540fa9f5797ae3f52c0d8028c78fccd4540835550acae3f52c0fb2e5ba1fecd454034ac9800b23f52c078503f5efecd454075560becb13f52c0c0649934fccd45406bcbca40af3f52c08b09206bfccd4540
  bbox:
  - -72.9952394
  - 43.6092592
  - -72.9950312
  - 43.6093332
publishable: false
---

# 14000133 — Watkins School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- 1897 Colonial Revival 2.5-story brick school, marble trim, hipped slate roof with flared eaves, slate dormers, recessed columned entries east/west, arcades of arch-topped side windows, marble belt courses/keystones/water table, 3x10 bays with projecting pavilions.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen d5ed89e7 score 38.6, dist 1.4m, area 121m2; evidence ['dist 1.4m']. Rejected neighbours: fd8479d8 (35, 5m), 8ca11cb1 (22, 18m). Anchor = footprint ring vertex-mean (-72.99510881666667, 43.609286266666665), never
the NRHP point ([-72.99503352699998, 43.60925451000003]). Identity: matched (score>=34).
Footprint problem: none.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 3°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   10 front bays, 3 side bays, window bands [(1.2, 3.2), (4.6, 6.6)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.32, 0.34, 0.38];
   eave 7.6 m, roof ridge 11.4 m, overall 11.4 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-a.json`): **HELD, mean 2.8/5**
(massing_roof 3, openings_bays 3,
features 2.5, materials_color 2,
footprint_fit 3.5). Identity: matched (score>=34) (score 38.6, 1.4m, area 120.6m2).
Footprint problem: none.
Largest discrepancy: Hipped roof, dormer and arched window arcades read, but projecting pavilions, recessed columned east/west entries, marble belt courses/keystones/water table are weak, one side blank, beige instead of brick/marble.

Stage-5 changes, addressing that discrepancy first: Projecting end pavilions with hip roofs added to the 3x10-bay front, regular arched window arcades on both front levels between them, marble belt courses/water table bands, and recessed columned entries built on the east and west elevations (filling the blank side); glazing darkened (accent was marble-white) and brick darkened against marble trim.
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
