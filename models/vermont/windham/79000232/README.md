---
nrhp_ref: '79000232'
name: Rockingham Meetinghouse
state: vermont
county: Windham
city: Rockingham
address: Off VT 103
gers_id: 32897b51-4a3d-4cf4-a6a2-1f209763169d
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Main block inset
  with 2-story enclosed stair porches on both gable ends inside the outline, central pedimented Doric
  doorway, modillion brackets, corner pilasters and large regular 20/20 sash on 7-bay facades; slab porch
  removed. Still held: side sash render sparse/irregular rather than a full 7-bay rhythm, stair porch
  reads small, and footprint fit remains below bar.'
lon: -72.48619413333334
lat: 43.1877331
eave_height_m: 6.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000232.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000232.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000232
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Main block inset
    with 2-story enclosed stair porches on both gable ends inside the outline, central pedimented Doric
    doorway, modillion brackets, corner pilasters and large regular 20/20 sash on 7-bay facades; slab
    porch removed. Still held: side sash render sparse/irregular rather than a full 7-bay rhythm, stair
    porch reads small, and footprint fit remains below bar.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-a)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
footprint_problem: named footprint; stair porches inside outline
sculpt: sculpt.py
anchor:
  lon: -72.48619413333334
  lat: 43.1877331
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000000932022a1c1f52c0cb3d6e090a9845401f09a0bd1f1f52c0c07b478d0998454019d69ea31f1f52c0208ab8ef07984540e4ed5234201f52c0c0536ddc0798454084b70721201f52c0df2a99ad06984540ba9f53901f1f52c0d320bbc106984540148c94771f1f52c0a4a2563d05984540feb4f6e31b1f52c01ba5a6b805984540ce4763fe1b1f52c050560c570798454099d87c5c1b1f52c06dcbdb6c079845402daf5c6f1b1f52c090b52b9908984540631e43111c1f52c073405c83089845400932022a1c1f52c0cb3d6e090a984540
  bbox:
  - -72.4863406
  - 43.1876599
  - -72.486045
  - 43.1878063
publishable: false
---

# 79000232 — Rockingham Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- Rockingham Meetinghouse: 2.5-story wood frame clapboard, slate gable roof, 7-bay south/north facades, central pedimented Doric doorway, 20/20 sash 6x3ft, modillion cornice, 5-bay gable ends with 2-story enclosed stair porches.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 32897b51 score 78.1, dist 16.4m, area 286m2, named 'Rockingham Meeting-House'; evidence ['dist 16.4m', 'polygon-overlap 1.00', "name-sim 0.98 'Rockingham Meeting-House'"]. Rejected neighbours: 45d59ba2 (30, 64m), 41b3e6da (0, 281m). Anchor = footprint ring vertex-mean (-72.48619413333334, 43.1877331), never
the NRHP point ([-72.48643554613858, 43.18790805947879]). Identity: confident.
Footprint problem: named footprint; stair porches inside outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 5°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   7 front bays, 5 side bays, window bands [(1.0, 3.2), (4.4, 6.4)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.32, 0.34, 0.38];
   eave 6.8 m, roof ridge 10.6 m, overall 10.6 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.7, HELD): White clapboard 2.5-story gable meetinghouse reads and bay counts are coded 7x5, but rectangle is 1.23x footprint, 2-story enclosed stair porches on gable ends in photo 1 are replaced by a small slab porch, central pedimented Doric doorway/modillion cornice absent, 20/20 sash render as clustered slits.

Fix applied: Main meetinghouse block inset to footprint with 2-story enclosed stair porches on both gable ends (inside outline); central pedimented Doric doorway, modillion brackets, corner pilasters and large regular 20/20 sash on 7-bay facades; slab porch removed.
