---
nrhp_ref: '85000959'
name: Pond Road Chapel
state: vermont
county: Windham
city: Vernon
address: 'Pond Rd., Town Hwy. #2'
gers_id: 05064004-d3de-425c-96e4-8ee8615b9032
status: finished
held_reason: null
lon: -72.51137012000001
lat: 42.74716814
eave_height_m: 4.0
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000959.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000959.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000959
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: independent (judge-windham-b)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
footprint_problem: assumptive nearest 11m, size matches 24x34ft
sculpt: sculpt.py
anchor:
  lon: -72.51137012000001
  lat: 42.74716814
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000009ab1683abb2052c0c5ff1d51a15f45402ad1483ab92052c0bf0e9c33a25f4540181ea0a0b92052c0c4f3ad6aa45f454054f135bab92052c0c4f3ad6aa45f4540535e2ba1bb2052c05fd218ada35f45409ab1683abb2052c0c5ff1d51a15f4540
  bbox:
  - -72.511452
  - 42.7471105
  - -72.5113054
  - 42.7472051
publishable: true
---

# 85000959 — Pond Road Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- Pond Road/Advent Chapel: 3x3-bay 1-story vernacular Greek Revival clapboard 24x34ft brick foundation, slate gable roof pedimented east front, box cornice returns, 6/6 sash louvered shutters, central entrance, rear ridge chimney.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 05064004 score 28.9, dist 11.1m, area 84m2; evidence ['dist 11.1m']. Rejected neighbours: 1bc28a99 (0, 295m), 0a615319 (0, 298m). Anchor = footprint ring vertex-mean (-72.51137012000001, 42.74716814), never
the NRHP point ([-72.51145886799998, 42.74701331400007]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive nearest 11m, size matches 24x34ft.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 15°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 3 side bays, window bands [(1.1, 3.4)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.32, 0.34, 0.38];
   eave 4.0 m, roof ridge 7.0 m, overall 7.0 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 3.3, HELD): Closest of the tranche on size (10.4x8.2 m vs 24x34 ft) and 3x3 bays, but windows are placed on the documented blind rear facade, the flush-board pediment, box-cornice returns and louvered vents are absent, and shutters, foundation band and oversized rear chimney all read green.

Fix applied: Blind rear facade cleared of windows; flush-board pediment panel, box-cornice returns and louvered gable vents added to the pedimented east front; shutters, brick foundation band and small rear ridge chimney recoloured (dark sash accent, slate shutters/chimney) instead of all reading green; 3x3 bays and documented 24x34 ft size retained.
