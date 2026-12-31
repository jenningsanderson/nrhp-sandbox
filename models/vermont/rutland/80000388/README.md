---
nrhp_ref: '80000388'
name: St. Peter's Church and Mount St. Joseph Convent Complex
state: vermont
county: Rutland
city: Rutland
address: Convent Ave., Meadow and River Sts.
gers_id: c0caef6a-b843-438a-a97c-f80d569bb5e0
status: finished
held_reason: null
lon: -72.98569542222222
lat: 43.60242723333333
eave_height_m: 11.0
total_height_m: 38.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000388.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000388.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000388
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
footprint_problem: point-in footprint is the church (150x71 ft); other 5 complex buildings separate footprints,
  not modelled; Overture height ignores spire
sculpt: sculpt.py
anchor:
  lon: -72.98569542222222
  lat: 43.60242723333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000735d424f143f52c09bd9f85d22cd454067536463143f52c04d501e7123cd454083d668de163f52c0dc80cf0f23cd4540b35a05d6163f52c0cbb9b99d22cd4540953ebece173f52c00c4d237722cd4540a13193a8173f52c00191346e20cd4540d619df17173f52c0b4c5da8420cd4540e884d041173f52c09c9db1d41fcd4540716b77b4163f52c0dced1fb017cd4540d68c0c72173f52c041fb479517cd4540367e3c4f173f52c072fbe59315cd45406c2409c2153f52c0661f1acc15cd4540254795bc153f52c0ae89607715cd454002d30e24143f52c0cb2c42b115cd45404fcf166b133f52c077cc8af216cd45408586b47c133f52c07d13f9e417cd4540c7a98c35123f52c05ffa4d1718cd45406787aefa123f52c0a73ffb9122cd4540735d424f143f52c09bd9f85d22cd4540
  bbox:
  - -72.9858281
  - 43.6022176
  - -72.9854864
  - 43.6026441
publishable: true
---

# 80000388 — St. Peter's Church and Mount St. Joseph Convent Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- St. Peter's Church (1868-73, Keely): Gothic Revival rock-faced limestone, marble trim, steep polychrome slate gable roof, asymmetrical tower + spire matching 150-ft length, 71-ft width, half-octagonal apse, pointed-arch stained glass, triangular dormers on aisle slopes, 5-bay north gable front.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen c0caef6a score 90.0, dist 0.0m, area 975m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: b79eac32 (17, 23m), 25c6a954 (15, 25m). Anchor = footprint ring vertex-mean (-72.98569542222222, 43.60242723333333), never
the NRHP point ([-72.98569471199994, 43.60239169500005]). Identity: confident.
Footprint problem: point-in footprint is the church (150x71 ft); other 5 complex buildings separate footprints, not modelled; Overture height ignores spire.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 96°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 8 side bays, window bands [(2.0, 8.6)].
3. Materials/refinement: ashlar texture, wall [0.74, 0.7, 0.64], roof [0.36, 0.4, 0.44];
   eave 11.0 m, roof ridge 19.5 m, overall 38.0 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-b.json`): **HELD, mean 3.3/5**
(massing_roof 3.5, openings_bays 3.5,
features 3.0, materials_color 3.0,
footprint_fit 3.5). Identity: confident (point-in, score 90.0).
Footprint problem: point-in footprint is the church (150x71 ft); other 5 complex buildings separate footprints, not modelled; Overture height ignores spire.
Largest discrepancy: Recognizable Gothic church at near-documented scale (46.3x25.8 m bounds vs 150x71 ft) with tower/spire and tall arch windows, but the half-octagonal apse is a rectangular end, aisle slopes carry generic dormer boxes instead of triangular dormers, buttresses/marble trim are absent, and rock-faced limestone + polychrome slate render as plain beige/grey; other 5 complex buildings not modelled.

Stage-5 changes, addressing that discrepancy first: Half-octagonal apse built at the west end (prism within the footprint bounds, cap roof, tall gothic apse windows) replacing the rectangular end; generic dormer boxes on the gable front removed and triangular dormers placed on both aisle (north/south) roof slopes; stepped buttresses added between the side bays, marble trim bands at foundation/eave, and limestone walls with dark stained-glass accent and slate-blue polychrome roof colour.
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
