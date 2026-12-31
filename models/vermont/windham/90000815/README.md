---
nrhp_ref: '90000815'
name: Milldean and Alexander--Davis House
state: vermont
county: Windham
city: Grafton
address: Main St. near town center
gers_id: 60802894-45a1-4e3f-9626-7cb1601ecb6d
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix verified: 3x4-bay
  gable-front Milldean, right-bay entrance under blind arch, no main-roof dormers, dark shutters/soapstone
  lintels, clapboard rear wing/ell separate. Still held: Alexander-Davis house absent, chimneys read on
  roof slope not flush west gable, ells blank cream masses.'
lon: -72.60728943333334
lat: 43.172172450000005
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000815.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000815.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000815
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix verified:
    3x4-bay gable-front Milldean, right-bay entrance under blind arch, no main-roof dormers, dark shutters/soapstone
    lintels, clapboard rear wing/ell separate. Still held: Alexander-Davis house absent, chimneys read
    on roof slope not flush west gable, ells blank cream masses.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-b)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
footprint_problem: matched footprint is Milldean main block; Alexander-Davis house/wing masses in outline/separate,
  not separately modelled
sculpt: sculpt.py
anchor:
  lon: -72.60728943333334
  lat: 43.172172450000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000028a6c123e02652c00876fc17089645406bb52c04de2652c05cf0582206964540a7bfa8eedb2652c0d789cbf10a96454054d5bac3dc2652c0e2a716b60b964540d021156bdd2652c0726836340a964540e1fc97b5de2652c07d10b8640b96454028a6c123e02652c00876fc1708964540
  bbox:
  - -72.6074304
  - 43.1720622
  - -72.6071736
  - 43.1722324
publishable: false
---

# 90000815 — Milldean and Alexander--Davis House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- Milldean and Alexander-Davis House: matching brick houses, Milldean c.1831 2.5-story brick six-course American bond, splayed flat arches soapstone sills louvered shutters, rear north wing clapboard gable dormers, granite steps; second house/wing in complex.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 60802894 score 35.7, dist 4.3m, area 195m2; evidence ['dist 4.3m']. Rejected neighbours: 3f038bb7 (23, 17m), b0df1739 (14, 26m). Anchor = footprint ring vertex-mean (-72.60728943333334, 43.172172450000005), never
the NRHP point ([-72.60743954799995, 43.172183818000065]). Identity: matched (score>=34).
Footprint problem: matched footprint is Milldean main block; Alexander-Davis house/wing masses in outline/separate, not separately modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 58°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 5 side bays, window bands [(1.0, 2.9), (4.1, 6.0)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.32, 0.34, 0.38];
   eave 6.8 m, roof ridge 10.2 m, overall 10.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.6, HELD): Only a single rectangular brick block is modelled: the Alexander-Davis house is absent, the documented 3-bay south gable facade with right-bay entrance ensemble becomes a 3-bay long eaves front with centred door, two dormers are added to the main roof, and ridge chimneys replace the twin chimneys flush with the west wall; splayed arches/shutters read as white panels.

Fix applied: Milldean rebuilt as its documented 3-by-4-bay gable-front form: 3-bay south gable facade with right-bay entrance under a semielliptical blind arch (centred door on a long eaves front removed), no dormers on the main roof, twin chimneys flush with the west gable wall replacing ridge chimneys, splayed-arch soapstone lintels and dark shutters instead of white panels; clapboard rear wing (with its dormers) and side ell as separate lower masses. Alexander-Davis remains a separate footprint, not modelled.
