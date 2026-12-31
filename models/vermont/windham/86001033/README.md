---
nrhp_ref: '86001033'
name: Wheelock House
state: vermont
county: Windham
city: Townshend
address: CR 30
gers_id: 6ad8cf80-2aa5-48ec-afcd-77c40e99c9b0
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Fix verified: east
  ell/shed separated, two-story tetrastyle portico with octagonal columns/entablature replacing slab porch,
  pedimented gables. Still held: paneled corner pilasters/triglyphs not legible, front 5-bay rhythm obscured
  by portico, assumptive identity.'
lon: -72.66345185
lat: 43.033327299999996
eave_height_m: 6.8
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001033.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001033.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001033
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Fix verified:
    east ell/shed separated, two-story tetrastyle portico with octagonal columns/entablature replacing
    slab porch, pedimented gables. Still held: paneled corner pilasters/triglyphs not legible, front 5-bay
    rhythm obscured by portico, assumptive identity.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-b)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
footprint_problem: named footprint 39m from NRHP point; ell merged, barn separate
sculpt: sculpt.py
anchor:
  lon: -72.66345185
  lat: 43.033327299999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008ec87729752a52c0943f29a4468445400a54b593772a52c05f741eba45844540b15307d4762a52c0cd50267f4184454036c8c969742a52c0021c3169428445408ec87729752a52c0943f29a446844540
  bbox:
  - -72.6635484
  - 43.0332488
  - -72.6633553
  - 43.0334058
publishable: false
---

# 86001033 — Wheelock House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- c.1858 Wheelock House Greek Revival: 2.5-story clapboard slate gable roof, 5-bay eaves front with 3-bay columned portico octagonal columns, paneled corner pilasters, pedimented gables, 6/6 sash, 1.5-story east ell + shed, barn separate.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 6ad8cf80 score 26.0, dist 39.0m, area 184m2, named 'Wheelock House'; evidence ["name-sim 1.00 'Wheelock House'"]. Rejected neighbours: 843411cb (7, 33m), 36c06245 (0, 57m). Anchor = footprint ring vertex-mean (-72.66345185, 43.033327299999996), never
the NRHP point ([-72.66303357599998, 43.03363074300006]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: named footprint 39m from NRHP point; ell merged, barn separate.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 105°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 3 side bays, window bands [(1.0, 2.9), (4.1, 6.0)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.32, 0.34, 0.38];
   eave 6.8 m, roof ridge 10.4 m, overall 10.4 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 3.1, HELD): East ell/shed are merged into a 14.9x12.5 m rectangle; the tetrastyle portico with molded octagonal columns and full Doric entablature is a one-story flat slab with rail, paneled corner pilasters and pedimented gables are absent, and side elevations get 3 bays where the south gable is documented four-bay.

Fix applied: East ell and shed separated from the main block instead of a merged 14.9x12.5 m rectangle; portico rebuilt as a two-story tetrastyle portico with molded octagonal columns and Doric entablature/triglyphs (flat slab and rail removed), paneled corner pilasters and pedimented gable panels added; gable-end elevation given its documented four bays with off-center secondary entrance.
