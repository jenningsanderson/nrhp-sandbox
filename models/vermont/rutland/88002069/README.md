---
nrhp_ref: '88002069'
name: Allen, Nathan, House
state: vermont
county: Rutland
city: Pawlet
address: VT 30
gers_id: 5ef23775-e27d-4092-82de-09e39bad852f
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Invented porch removal,
  sidelighted central entrance, marble lintels and four quadrant chimneys fix stage-3 features, but the
  documented 42x32 ft (12.8x9.8 m) house is still a 23.2x19.9 m full-height rectangle with kitchen ell/north
  wing as partition/shed overlays, on an assumptive-nearest footprint.
lon: -73.1848009
lat: 43.36271373
eave_height_m: 6.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002069.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002069.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002069
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Invented porch
    removal, sidelighted central entrance, marble lintels and four quadrant chimneys fix stage-3 features,
    but the documented 42x32 ft (12.8x9.8 m) house is still a 23.2x19.9 m full-height rectangle with kitchen
    ell/north wing as partition/shed overlays, on an assumptive-nearest footprint.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.5
  - 2.0
footprint_problem: assumptive nearest (8.3m); ell/wing merged in footprint, barn/shed separate
sculpt: sculpt.py
anchor:
  lon: -73.1848009
  lat: 43.36271373
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000d606825bd24b52c0ce8877256eae4540f464485fd24b52c0bab5f1cc70ae4540040f1d4cd44b52c0a97812c770ae4540e7b05648d44b52c0aa0eb9196eae4540c3a9c596d44b52c0808f0b186eae4540f32d628ed44b52c00a93f30f6cae454099c8bbd9d54b52c03a1790076cae4540c84c58d1d54b52c0822beadd69ae4540958dbdcdd14b52c0c41a78ff69ae45404dc752dad14b52c02187d2286eae4540d606825bd24b52c0ce8877256eae4540
  bbox:
  - -73.1849274
  - 43.3626058
  - -73.1846804
  - 43.3628174
publishable: false
---

# 88002069 — Allen, Nathan, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- Nathan Allen House c.1834: transitional Federal-Greek Revival 2.5-story marble-trimmed brick, slate gable roof, quadrant chimneys, symmetrical 5-bay east facade sidelighted central entrance, brick kitchen ell rear, wood-frame north wing.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 5ef23775 score 31.7, dist 8.3m, area 324m2; evidence ['dist 8.3m']. Rejected neighbours: 5e7b5eeb (0, 263m), cd94d7d2 (0, 69m). Anchor = footprint ring vertex-mean (-73.1848009, 43.36271373), never
the NRHP point ([-73.18493108199993, 43.36253090800005]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive nearest (8.3m); ell/wing merged in footprint, barn/shed separate.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 91°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 3 side bays, window bands [(1.0, 3.0), (4.2, 6.0)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.32, 0.34, 0.38];
   eave 6.6 m, roof ridge 10.0 m, overall 10.0 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-b.json`): **HELD, mean 2.7/5**
(massing_roof 2.5, openings_bays 3.0,
features 2.5, materials_color 3.5,
footprint_fit 2.0). Identity: assumptive-nearest (score 31.7, 8.3m, weak; flagged).
Footprint problem: assumptive nearest (8.3m); ell/wing merged in footprint, barn/shed separate.
Largest discrepancy: Documented 42x32 ft (12.8x9.8 m) brick house modelled as a 23.2x19.9 m rectangle with kitchen ell and north wing merged unpartitioned; an invented front porch replaces the sidelighted central entrance, and quadrant chimneys are only two generic stacks; identity assumptive-nearest.

Stage-5 changes, addressing that discrepancy first: Invented front porch removed; sidelighted central entrance with pilasters/entablature on the symmetrical five-bay front, marble lintel strips over the front sash, and four quadrant chimneys replacing the two generic stacks; main documented block partitioned from the kitchen ell/north wing with partition strips and a rear kitchen-ell shed slope, front fenestration confined to the main block; dark glazing, marble foundation in trim, brick chimneys in wall material.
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
