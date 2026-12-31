---
nrhp_ref: '04000771'
name: Sabin--Wheat Farm
state: vermont
county: Windham
city: Putney
address: 346 Westminster Rd.
gers_id: 8aa9c9d1-140a-4dee-854a-5559131352b2
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Decomposition into
  2.5-story 5-bay Italianate farmhouse, 1-story kitchen ell and separate barn mass with bracket cornice/peaked
  lintels/shutters/shed porch fixes the single-rectangle stage 3. Still held: farmhouse roof reads hipped/pyramidal,
  barn mass is oversized and blank, windows are sparse small slits, and identity remains assumptive-nearest
  on a merged footprint.'
lon: -72.5316810263158
lat: 42.99982716842106
eave_height_m: 6.8
total_height_m: 10.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000771.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000771.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000771
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Decomposition
    into 2.5-story 5-bay Italianate farmhouse, 1-story kitchen ell and separate barn mass with bracket
    cornice/peaked lintels/shutters/shed porch fixes the single-rectangle stage 3. Still held: farmhouse
    roof reads hipped/pyramidal, barn mass is oversized and blank, windows are sparse small slits, and
    identity remains assumptive-nearest on a merged footprint.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-a)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 2.0
footprint_problem: assumptive nearest 6m (score 33.8); merged footprint includes ell/barn mass, modelled
  as house block
sculpt: sculpt.py
anchor:
  lon: -72.5316810263158
  lat: 42.99982716842106
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001400000045cbcbab042252c004d660d0f87f45402da006c2042252c0fd5470d3fa7f45405736bdd5042252c06df0749dfc7f454080fa850d052252c0f0726c98fc7f45405633219c052252c0a379008bfc7f45405cedbce8062252c08b09206bfc7f45406d52769f082252c0799e2e41fc7f454001405fc4082252c091e0fc3cfc7f45402b0428fc082252c01463f437fc7f454036678ef6092252c038afa01ffc7f4540a2a7b7f5092252c02c77b00ffc7f4540e36833f3092252c0bbd573d2fb7f454031348ddc092252c06e861bf0f97f454060b829d4092252c009658632f97f45403c3e6bc8092252c05d216239f87f4540561c188a052252c022ef0b9ef87f45407435c357052252c083932353f47f454010be41c5022252c006723f96f47f4540f3a496f7022252c0154152faf87f454045cbcbab042252c004d660d0f87f4540
  bbox:
  - -72.5318581
  - 42.9996437
  - -72.5314191
  - 42.9998967
publishable: false
---

# 04000771 — Sabin--Wheat Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- 1861 Italianate Georgian-plan farmhouse reworking c.1790 house: 2.5-story clapboard, slate roof, paired bracket cornice, peaked window lintels, louvered shutters, 5-bay west front, 4-bay south gable with shed porch, 1-story kitchen ell east.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 8aa9c9d1 score 33.8, dist 6.2m, area 530m2; evidence ['dist 6.2m']. Rejected neighbours: a1fc806c (0, 219m), 5c4ecacc (0, 152m). Anchor = footprint ring vertex-mean (-72.5316810263158, 42.99982716842106), never
the NRHP point ([-72.53143980599998, 42.99959513300007]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive nearest 6m (score 33.8); merged footprint includes ell/barn mass, modelled as house block.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 4°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 4 side bays, window bands [(1.0, 2.9), (4.1, 6.0)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.32, 0.34, 0.38];
   eave 6.8 m, roof ridge 10.4 m, overall 10.4 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.0, HELD): Merged house+ell+barn footprint extruded as one 34x27.9m rectangle (1.8x footprint area) under a shallow gable: the 2.5-story 5-bay Italianate farmhouse, 1-story kitchen ell and barns in photo 1 are indistinguishable, porch is a tiny slab, windows are slits clustered on blank walls, bracket cornice/peaked lintels/shutters not legible.

Fix applied: Merged outline decomposed into 2.5-story 5-bay Italianate farmhouse (west), 1-story kitchen ell (east) and separate lower barn mass (south-east), each with its own roof; bracket cornice, peaked lintels and louvered shutters on the west front, shed porch on the 4-bay south gable.
