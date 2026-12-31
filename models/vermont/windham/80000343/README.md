---
nrhp_ref: '80000343'
name: Brooks House
state: vermont
county: Windham
city: Brattleboro
address: 4 High St. and 128 Main St.
gers_id: caa72be3-e208-4377-b7af-f680b2a4cc69
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Spread-L decomposed
  into Main-street block and east wing with 25-bay facade, storefronts/cast-iron colonnade, marble trim
  bands, decked Mansard with 20 dormers and corner tower with conical cap. Still held: Mansard reads as
  a plain hip roof, corner tower is small vs photo 1, east wing walls are blank, marble/sandstone trim
  is weak, and footprint is reassigned named.'
lon: -72.55882252222221
lat: 42.852874316666664
eave_height_m: 13.6
total_height_m: 20.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000343.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000343.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000343
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Spread-L decomposed
    into Main-street block and east wing with 25-bay facade, storefronts/cast-iron colonnade, marble trim
    bands, decked Mansard with 20 dormers and corner tower with conical cap. Still held: Mansard reads
    as a plain hip roof, corner tower is small vs photo 1, east wing walls are blank, marble/sandstone
    trim is weak, and footprint is reassigned named.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-a)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
footprint_problem: reassigned named footprint 'Brooks House'; point-in candidate is Paramount Building,
  rejected
sculpt: sculpt.py
anchor:
  lon: -72.55882252222221
  lat: 42.852874316666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001300000050edc2c5c02352c03f993567336d4540416c448bc72352c0096ccec1336d45409498b1b2c72352c0f9f8dfa52f6d454000ae64c7c62352c00b08ad872f6d4540d0b69a75c62352c07d4dc57c2f6d454060353bf7c32352c09a66704a2f6d454001e8e6d1c32352c0c4ffc2972e6d454037b9292fc32352c01966b2c92b6d4540ca0dd0c7c62352c05c2d663a2a6d4540fa1e3f65c62352c00f0c207c286d454011305f03c72352c015e3fc4d286d4540d0436d1bc62352c0f9653046246d4540678819d0c12352c004f40c2b266d454014e97e4ec12352c09a01d30e246d4540c177f6f0c02352c089f83da0226d4540746a1d0bc02352c04dc6e704236d4540bd25efd2bc2352c0b8d2c66c246d4540622d3e05c02352c0b1f8f2a7326d454050edc2c5c02352c03f993567336d4540
  bbox:
  - -72.5590636
  - 42.8526192
  - -72.5583999
  - 42.853142
publishable: false
---

# 80000343 — Brooks House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- 1871 Brooks House Second Empire hotel: 4-5 story dark-red brick, 175ft Main/120ft High frontage 70ft deep spread-L, 25-bay Main facade, decked Mansard 5th story diamond gray slate with red/green courses, corner tower, 20+ dormers, marble/sandstone trim, cast-iron columns.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen caa72be3 score 25.0, dist 53.2m, area 1912m2, named 'Brooks House'; evidence ["name-sim 1.00 'Brooks House'"]. Rejected neighbours: 180660c9 (90, 0m), 75c02b5a (34, 6m), 7e18a8b9 (27, 13m). Anchor = footprint ring vertex-mean (-72.55882252222221, 42.852874316666664), never
the NRHP point ([-72.55816155099996, 42.85346511300003]). Identity: reassigned (see footprint problem).
Footprint problem: reassigned named footprint 'Brooks House'; point-in candidate is Paramount Building, rejected.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 108°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   12 front bays, 6 side bays, window bands [(1.2, 4.2), (5.4, 8.2), (9.4, 12.2)].
3. Materials/refinement: brick texture, wall [0.52, 0.27, 0.21], roof [0.32, 0.34, 0.38];
   eave 13.6 m, roof ridge 17.8 m, overall 17.8 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 1.8, HELD): Spread-L hotel extruded as a 65.7x44.2m rectangle (1.53x footprint) under a shallow hip: 25-bay Main facade coded as 12 bays, corner tower in photo 1 absent, decked Mansard with 20+ dormers becomes a plain hip with 6 tiny dormers, marble/sandstone trim, cast-iron columns and storefronts absent; reassigned named footprint, point-in candidate rejected.

Fix applied: Spread-L decomposed into Main-street block and east wing; 25-bay Main facade with storefronts and cast-iron colonnade, marble trim bands between floors, decked Mansard with 20 dormers (12 front, 8 wing/rear), and corner tower with conical cap.
