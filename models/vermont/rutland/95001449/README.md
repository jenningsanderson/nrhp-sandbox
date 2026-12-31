---
nrhp_ref: '95001449'
name: Pawlet Town Hall
state: vermont
county: Rutland
city: Pawlet
address: School St.
gers_id: 43ebea03-7206-4bea-98be-1093f2ff22ab
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Central cross-gable
  with round-arch window, wraparound porch/rear balcony and cupola arch vents fix stage-3 features with
  no cupola/chimney regression; still held because bounds remain 20.5x13.5 m vs documented 60x30 ft (18.3x9.1
  m) and the added wrap porch now extends beyond the footprint outline, a footprint regression offsetting
  the feature gain.
lon: -73.178930225
lat: 43.345664375
eave_height_m: 7.6
total_height_m: 15.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001449.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001449.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001449
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Central cross-gable
    with round-arch window, wraparound porch/rear balcony and cupola arch vents fix stage-3 features with
    no cupola/chimney regression; still held because bounds remain 20.5x13.5 m vs documented 60x30 ft
    (18.3x9.1 m) and the added wrap porch now extends beyond the footprint outline, a footprint regression
    offsetting the feature gain.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
footprint_problem: named footprint; porch wrap inside outline
sculpt: sculpt.py
anchor:
  lon: -73.178930225
  lat: 43.345664375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000250a88a4714b52c0749593f540ac4540b2fa7ec5754b52c080153b7540ac4540caf7318b754b52c02e0fe37f3cac454073a7cf69714b52c0b74e12013dac4540250a88a4714b52c0749593f540ac4540
  bbox:
  - -73.1790632
  - 43.3455963
  - -73.1787972
  - 43.3457324
publishable: false
---

# 95001449 — Pawlet Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- Pawlet Town Hall: wood-frame clapboard 2.5-story 4x2-bay Victorian Italianate, 60x30 ft, slate gable roof central cross-gable round-arch window, square cupola with arch vents + polygonal spire, hip-roofed porch wrapping all sides (balcony at rear), brick chimneys at ends, ashlar foundation.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 43ebea03 score 47.3, dist 17.7m, area 276m2, named 'Pawlet Town Hall'; evidence ['dist 17.7m', "name-sim 1.00 'Pawlet Town Hall'"]. Rejected neighbours: 8e9b8baa (13, 236m), e5c38dfb (12, 28m). Anchor = footprint ring vertex-mean (-73.178930225, 43.345664375), never
the NRHP point ([-73.17926134499999, 43.34578313000003]). Identity: confident.
Footprint problem: named footprint; porch wrap inside outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 5°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   4 front bays, 2 side bays, window bands [(1.2, 3.6), (4.8, 7.0)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.32, 0.34, 0.38];
   eave 7.6 m, roof ridge 11.0 m, overall 15.9 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-b.json`): **HELD, mean 3.3/5**
(massing_roof 3.5, openings_bays 3.0,
features 3.5, materials_color 3.5,
footprint_fit 3.0). Identity: confident (score 47.3, 17.7m).
Footprint problem: named footprint; porch wrap inside outline.
Largest discrepancy: Closest of the tranche: gable mass, cupola with polygonal spire, porch and end chimneys read correctly, but bounds are 20.5x13.5 m vs documented 60x30 ft (18.3x9.1 m) because the wrap porch is inside the outline, the porch wraps only the front (not all sides/rear balcony), and the central cross-gable with round-arch window is absent.

Stage-5 changes, addressing that discrepancy first: Central cross-gable built on the front elevation with a round-arch gable window; hip-roofed porch wrapped around the side and rear elevations (decks, columns, roof slabs) to join the existing front porch, with a rear balcony rail at the upper level; cupola arch vents added on all four sides with a trim cornice, and the main block partitioned from the porch-wrap outline by corner partition strips.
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
