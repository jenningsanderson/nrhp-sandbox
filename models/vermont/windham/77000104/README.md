---
nrhp_ref: '77000104'
name: Round Schoolhouse
state: vermont
county: Windham
city: Brookline
address: S of Brookline
gers_id: 0df6d284-c058-44fb-aef6-95fb298a0340
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Drum centred at
  documented 20ft diameter with round stone foundation, painted cornice/iron hoop bands and rectangular
  floating bands removed; south entrance extension and 1910 woodshed as separate masses, king-post finial,
  darker brick coded. Still held: woodshed/extension mass dominates the drum, drum brick reads tan in
  render, shed windows are oversized, and named footprint tail remains approximated.'
lon: -72.604171332
lat: 43.021521224
eave_height_m: 3.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000104.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000104.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000104
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Drum centred
    at documented 20ft diameter with round stone foundation, painted cornice/iron hoop bands and rectangular
    floating bands removed; south entrance extension and 1910 woodshed as separate masses, king-post finial,
    darker brick coded. Still held: woodshed/extension mass dominates the drum, drum brick reads tan in
    render, shed windows are oversized, and named footprint tail remains approximated.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-a)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.5
footprint_problem: named footprint includes entrance extension/woodshed; drum modelled round within outline,
  shed mass approximated
sculpt: sculpt.py
anchor:
  lon: -72.604171332
  lat: 43.021521224
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001a000000b5ff01d6aa2652c0ae1a3a2cc38245407fe9a342ab2652c0baf605f4c282454002b1b673ab2652c0ba9ae1abc2824540c01d4d9aab2652c0d252793bc2824540c01d4d9aab2652c0675a07acc1824540190a8e81ab2652c0790db045c18245402b025251ab2652c0d9b9c4ecc08245409714692cab2652c0ebc891cec0824540c66af3ffaa2652c08c9246bbc0824540f0a485cbaa2652c07a5567b5c0824540fcc56cc9aa2652c06e652e15c08245406d1ff296ab2652c09ee9ca0cc08245404fc12b93ab2652c0f27dcc62bd824540380fcc76aa2652c016f88a6ebd8245404f68a384aa2652c0c1638918c0824540e4277a85aa2652c0fdd75eb0c082454038e1b952aa2652c009104fc0c0824540265fbf16aa2652c080b67af3c08245406e0e21f8a92652c0eb52c83ac18245403e5c72dca92652c091aba289c182454020feabd8a92652c0f03d12e5c1824540d31b49dda92652c055d57036c2824540e5863a07aa2652c0b495f2b5c282454056116e32aa2652c013fa4fedc282454097170566aa2652c025654117c3824540b5ff01d6aa2652c0ae1a3a2cc3824540
  bbox:
  - -72.6042238
  - 43.0214046
  - -72.6041166
  - 43.0215812
publishable: false
---

# 77000104 — Round Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- 1822 Round Schoolhouse: unique 1-story round brick drum Flemish bond 20ft diameter, conical wood-shingle roof with king-post finial, stone foundation, five 2/2 windows, iron hoop rod, painted cornice band, small south brick entrance extension + 1910 woodshed.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 0df6d284 score 55.1, dist 5.6m, area 111m2, named 'Round School'; evidence ['dist 5.6m', "name-sim 0.83 'Round School'"]. Rejected neighbours: 6c1c562f (0, 273m), 68dbef90 (0, 256m). Anchor = footprint ring vertex-mean (-72.604171332, 43.021521224), never
the NRHP point ([-72.60428512499993, 43.021385398000064]). Identity: confident.
Footprint problem: named footprint includes entrance extension/woodshed; drum modelled round within outline, shed mass approximated.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 90°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 5 side bays, window bands [].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.45, 0.34, 0.26];
   eave 3.6 m, roof ridge 6.8 m, overall 6.8 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.4, HELD): Round brick drum and conical roof are the right idea and five windows are placed, but drum is offset in a 19.5x8.7m frame with a huge floating rectangular cornice/foundation band around it, entrance extension and woodshed in photo 1 are absent, king-post finial/iron hoop/painted cornice band missing, brick reads beige in render (texture only).

Fix applied: Drum centred at documented 20ft diameter with round stone foundation, painted cornice and iron hoop bands (rectangular floating bands removed); south entrance extension and 1910 woodshed modelled as separate masses in the footprint tail; king-post finial; darker brick.
