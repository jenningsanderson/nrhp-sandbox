---
nrhp_ref: '80000338'
name: Clementwood
state: vermont
county: Rutland
city: Rutland
address: Clement Rd.
gers_id: b9bfba20-64fb-4e51-a7af-849055d6ac39
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Pedimented pavilions,
  tall casements with balcony rails, dentiled cornice, belvedere arch windows and screened porch fix stage-3
  features, but main house+south wing still fill one 28.7x22.0 m hip-roofed rectangle; wings are partition
  overlays, not lower separate masses, so it still reads as a generic mansion block vs the Italian Villa
  photo.
lon: -73.00655574375
lat: 43.5998282875
eave_height_m: 7.4
total_height_m: 14.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000338.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000338.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000338
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Pedimented pavilions,
    tall casements with balcony rails, dentiled cornice, belvedere arch windows and screened porch fix
    stage-3 features, but main house+south wing still fill one 28.7x22.0 m hip-roofed rectangle; wings
    are partition overlays, not lower separate masses, so it still reads as a generic mansion block vs
    the Italian Villa photo.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
footprint_problem: footprint is main house + south wing; 4 estate outbuildings separate, not modelled
sculpt: sculpt.py
anchor:
  lon: -73.00655574375
  lat: 43.5998282875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000099ee1a996c4052c034b85274c9cc4540e06cce1c6d4052c04b283394c9cc45408db38e4f6d4052c07c84f5dac7cc45403914f4cd6c4052c0f9d3ebbbc7cc4540aacc391d6d4052c08f29690fc5cc454063a70ea86d4052c0d118f730c5cc45400f05d8ec6d4052c09c8136dec2cc4540bde13e726b4052c0a3cedc43c2cc4540767a94006b4052c0dc645419c6cc45407de1dfb1694052c077cdf5c7c5cc45407db3cd8d694052c094b256fec6cc4540e824a5ea684052c04186e9d6c6cc4540ca81c3b0684052c0ed0b8dccc8cc4540835c983b694052c02efb1aeec8cc45402f302b14694052c0a411d841cacc454075464a696c4052c03fea0a11cbcc454099ee1a996c4052c034b85274c9cc4540
  bbox:
  - -73.0067093
  - 43.5996785
  - -73.0063898
  - 43.5999471
publishable: false
---

# 80000338 — Clementwood

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- Clementwood (Fontbonne Hall): Italian Villa wood-frame clapboard main house, 2 stories on ashlar marble foundation, hip roof with rectangular belvedere, 3-bay elevations with projecting pedimented central pavilions, dentiled cornices, columned north porch, room-height casements with iron balconies, south wing, screened porch.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen b9bfba20 score 138.3, dist 0.0m, area 438m2, named 'Clementwood Mansion'; evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 1.00', "name-sim 0.73 'Clementwood Mansion'"]. Rejected neighbours: a6bc6024 (32, 38m), 5328b3de (30, 138m). Anchor = footprint ring vertex-mean (-73.00655574375, 43.5998282875), never
the NRHP point ([-73.00661364535496, 43.59980308453705]). Identity: confident.
Footprint problem: footprint is main house + south wing; 4 estate outbuildings separate, not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 80°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 3 side bays, window bands [(1.1, 3.6), (4.8, 6.8)].
3. Materials/refinement: clapboard texture, wall [0.9, 0.86, 0.76], roof [0.32, 0.34, 0.38];
   eave 7.4 m, roof ridge 10.6 m, overall 14.7 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-b.json`): **HELD, mean 2.6/5**
(massing_roof 2.5, openings_bays 2.5,
features 2.5, materials_color 3.0,
footprint_fit 2.5). Identity: confident (point-in, score 138.3).
Footprint problem: footprint is main house + south wing; 4 estate outbuildings separate, not modelled.
Largest discrepancy: Main house + south wing filled as one 28.7x22.0 m hip-roofed rectangle: projecting pedimented central pavilions, dentiled cornices, room-height casements with iron balconies and screened porch are absent, belvedere is a plain box, and 3-bay windows are oversize slabs, so it reads as a generic mansion block rather than the Italian Villa in the photo.

Stage-5 changes, addressing that discrepancy first: Projecting pedimented central pavilions added on front and rear elevations with tall room-height casements and iron-balcony rails/slabs at the upper front windows; dentiled cornice (brackets + double trim band) on all elevations, belvedere given arch windows on all four sides with a trim cornice, screened-porch panels between the front porch columns, and partition strips so the south/side wings read separately from the main Italian Villa block; glazing darkened against cream clapboard and ashlar foundation in trim.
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
