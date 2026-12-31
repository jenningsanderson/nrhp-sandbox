---
nrhp_ref: '11000517'
name: Broad Brook House
state: vermont
county: Windham
city: Guilford
address: 475 Coolidge Hwy.,
gers_id: c9216eed-c3bd-47d8-9a64-56757b7bb85b
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; 5x4-bay Federal
  main block separated from 1.5-story rear ell following the footprint notch, with centered entablature
  doorway/columns, louvered shutters and two ridge chimneys. Still held: ell roof is an oversized hip-like
  mass, ell fenestration is sparse, front windows render as black blocks, and ell remains merged in the
  named outline.'
lon: -72.5751412111111
lat: 42.81797663333334
eave_height_m: 6.8
total_height_m: 10.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000517.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000517.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000517
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; 5x4-bay Federal
    main block separated from 1.5-story rear ell following the footprint notch, with centered entablature
    doorway/columns, louvered shutters and two ridge chimneys. Still held: ell roof is an oversized hip-like
    mass, ell fenestration is sparse, front windows render as black blocks, and ell remains merged in
    the named outline.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-a)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
footprint_problem: none; named point-in footprint; ell merged in outline
sculpt: sculpt.py
anchor:
  lon: -72.5751412111111
  lat: 42.81797663333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000770481dfd02452c03f688709b4684540cad12d85d12452c0ce9838a8b3684540b308c556d02452c0ca011654af6845404fa84cd6cd2452c0d505bcccb0684540a247e757ce2452c051d9b0a6b26845408bf447bdcc2452c0c2604898b36845400e8bac90cd2452c0cc5eb69db6684540cb36267acf2452c062aefb7db5684540d729fb53cf2452c0df73bbf2b4684540770481dfd02452c03f688709b4684540
  bbox:
  - -72.5752881
  - 42.8178506
  - -72.5749963
  - 42.818073
publishable: false
---

# 11000517 — Broad Brook House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- 1817 Broad Brook House tavern/store: 2.5-story Federal 5x4-bay clapboard main block, gable roof corrugated metal, 1.5-story rear ell, two interior ridge chimneys, louvered shutters, centered doorway entablature. Photos PDF not digitized.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen c9216eed score 115.0, dist 0.0m, area 311m2, named 'Broad Brook House'; evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Broad Brook House'"]. Rejected neighbours: d0ace241 (25, 15m), eb8b3263 (11, 29m). Anchor = footprint ring vertex-mean (-72.5751412111111, 42.81797663333334), never
the NRHP point ([-72.57510569399994, 42.817968430000064]). Identity: confident.
Footprint problem: none; named point-in footprint; ell merged in outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 22°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 4 side bays, window bands [(1.0, 2.9), (4.1, 6.0)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.55, 0.57, 0.58];
   eave 6.8 m, roof ridge 10.2 m, overall 10.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.6, HELD): Photos not digitized: 22x17.7m rectangle (1.26x footprint) merges 5x4-bay Federal main block and 1.5-story rear ell into one deep block under one gable; centered doorway entablature and louvered shutters not legible, ell/chimney rhythm weak, long walls largely blank.

Fix applied: 5x4-bay Federal main block separated from 1.5-story rear ell (L-shaped lower masses following the footprint notch); centered doorway with entablature and columns, louvered shutters on the front, two interior ridge chimneys, regular ell fenestration.
