---
nrhp_ref: 05000806
name: Butterfield House
state: vermont
county: Windham
city: Grafton
address: 204 Main St.
gers_id: 17e3915c-947d-46c1-bf78-4f890e8762da
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; 5x5 main block
  separated from 1.5-story rear ell; full-facade 2-story recessed portico under pedimented gable on paneled
  polygonal columns with balcony/rail, corner pilasters and modillions replaces stacked slab porches.
  Still held: ell reads too tall/long, side fenestration is irregular with garbled window shapes, main
  roof reads hipped, and footprint is reassigned named.'
lon: -72.60715371250001
lat: 43.1716955
eave_height_m: 6.8
total_height_m: 10.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000806.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000806.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000806
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; 5x5 main block
    separated from 1.5-story rear ell; full-facade 2-story recessed portico under pedimented gable on
    paneled polygonal columns with balcony/rail, corner pilasters and modillions replaces stacked slab
    porches. Still held: ell reads too tall/long, side fenestration is irregular with garbled window shapes,
    main roof reads hipped, and footprint is reassigned named.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-a)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
footprint_problem: reassigned named footprint 'Grafton Public Library' (Butterfield House); NRHP point
  ~200m north
sculpt: sculpt.py
anchor:
  lon: -72.60715371250001
  lat: 43.1716955
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000001ac9795ad92652c0dff30d96fb954540fb8ff1cddb2652c0b42671b1fd95454048cbdcd7dc2652c050afef1efb954540b958ac3cdc2652c0dfb18e99fa9545405f97e13fdd2652c01c32d417f89545400c12ec09dc2652c03a37120df795454078f98cfada2652c057e828acf9954540438aa658da2652c0d4ade820f99545401ac9795ad92652c0dff30d96fb954540
  bbox:
  - -72.607254
  - 43.1716019
  - -72.6070162
  - 43.1718046
publishable: false
---

# 05000806 — Butterfield House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- Butterfield House c.1811-69, now Grafton Public Library: 2.5-story 5x5-bay main block + 1.5-story rear ell, clapboard, asphalt gable roofs, full-facade 2-story recessed portico under pedimented gable on paneled polygonal columns, modillion cornices, corner pilasters. Photos PDF not digitized.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 17e3915c score 0.0, dist 0.0m, area 206m2, named 'Grafton Public Library'; evidence ["reassigned named footprint 'Grafton Public Library' (Butterfield House); NRHP point ~200m north"]. Rejected neighbours: d11e8892 (0, 300m), 9d1126bd (0, 265m), 3b63be9a (0, 265m). Anchor = footprint ring vertex-mean (-72.60715371250001, 43.1716955), never
the NRHP point ([-72.60651548199996, 43.173479102000044]). Identity: reassigned (see footprint problem).
Footprint problem: reassigned named footprint 'Grafton Public Library' (Butterfield House); NRHP point ~200m north.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 59°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 5 side bays, window bands [(1.0, 2.9), (4.1, 6.0)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.25, 0.25, 0.27];
   eave 6.8 m, roof ridge 10.2 m, overall 10.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.5, HELD): Photos not digitized: 20x14.1m rectangle (1.36x footprint) merges 5x5-bay main block and 1.5-story rear ell into one mass; full-facade 2-story recessed portico under pedimented gable becomes stacked slab porches on stick columns wrapping a corner, paneled polygonal columns/modillions/corner pilasters absent; reassigned named footprint.

Fix applied: Main 5x5-bay block separated from 1.5-story rear (west) ell; full-facade 2-story recessed portico under pedimented gable on paneled polygonal columns with balcony slab/rail, corner pilasters and modillion brackets; no stacked slab porches.
