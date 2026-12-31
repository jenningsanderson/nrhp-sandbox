---
nrhp_ref: '78000244'
name: Sudbury School No. 3
state: vermont
county: Rutland
city: Sudbury
address: jct. of VT 30 and VT 73
gers_id: ab484f47-a513-4879-ab00-1551945f7bba
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Temple entablature/pilasters,
  semi-elliptical arch entry with keystone/date stone, rectangular grouped side sash, clapboard rear gable
  and chimney removal fix stage-3 features, but the model remains a 12.3x9.6 m gable box vs the documented
  22x30 ft (6.7x9.1 m) school on an assumptive-nearest footprint, with sparse small side windows.
lon: -73.20601590000001
lat: 43.796593400000006
eave_height_m: 3.8
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000244.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000244.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000244
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Temple entablature/pilasters,
    semi-elliptical arch entry with keystone/date stone, rectangular grouped side sash, clapboard rear
    gable and chimney removal fix stage-3 features, but the model remains a 12.3x9.6 m gable box vs the
    documented 22x30 ft (6.7x9.1 m) school on an assumptive-nearest footprint, with sparse small side
    windows.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.0
  - 2.0
footprint_problem: assumptive nearest (21m) at VT30/VT73 junction; size/form match nomination
sculpt: sculpt.py
anchor:
  lon: -73.20601590000001
  lat: 43.796593400000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004efd721c2e4d52c0e810dd58f5e545404efd721c2e4d52c0b724ac32f8e54540117d2d9e304d52c0b724ac32f8e54540117d2d9e304d52c0e810dd58f5e545404efd721c2e4d52c0e810dd58f5e54540
  bbox:
  - -73.2060924
  - 43.7965499
  - -73.2059394
  - 43.7966369
publishable: false
---

# 78000244 — Sudbury School No. 3

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- Sudbury School No. 3: small 22x30 ft one-story stone, gable front temple facade to VT 30, semi-elliptical brick arch entry with marble keystone, entablature/box cornice, grouped 2/2 side windows, clapboard rear gable, date stone 1829.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen ab484f47 score 18.9, dist 21.1m, area 119m2; evidence ['dist 21.1m']. Rejected neighbours: c21fc064 (0, 241m), 218dcb6d (0, 234m). Anchor = footprint ring vertex-mean (-73.20601590000001, 43.796593400000006), never
the NRHP point ([-73.20578990999996, 43.79639433600005]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive nearest (21m) at VT30/VT73 junction; size/form match nomination.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 0°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 5 side bays, window bands [(1.1, 2.9)].
3. Materials/refinement: stone texture, wall [0.66, 0.62, 0.56], roof [0.32, 0.34, 0.38];
   eave 3.8 m, roof ridge 6.6 m, overall 6.6 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-b.json`): **HELD, mean 2.4/5**
(massing_roof 2.5, openings_bays 2.5,
features 2.0, materials_color 3.0,
footprint_fit 2.0). Identity: assumptive-nearest (score 18.9, 21.1m, weak; flagged).
Footprint problem: assumptive nearest (21m) at VT30/VT73 junction; size/form match nomination.
Largest discrepancy: Model is a 12.3x9.6 m barn-like gable box vs the documented 22x30 ft (6.7x9.1 m) school: no temple-front entablature/box cornice, no semi-elliptical brick-arch entry with marble keystone (generic arch windows on all elevations, 3 front/5 side), no grouped 2/2 side windows, and the clapboard rear gable is stone-textured like the rest.

Stage-5 changes, addressing that discrepancy first: Temple front built on the gable end: full entablature/box cornice band, corner pilasters, semi-elliptical arch entry with marble keystone and date-stone panel in the pediment; generic arch windows on all elevations replaced by regular rectangular grouped 2/2 side sash (front 3 bays / side 5 bays after the bay-count fix) and the rear gable shown clapboard (trim) against the stone walls; invented chimney removed.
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
