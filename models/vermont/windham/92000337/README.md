---
nrhp_ref: '92000337'
name: District No. 1 Schoolhouse
state: vermont
county: Windham
city: Somerset
address: Somerset Rd.
gers_id: c22e021b-3b26-4a76-92a1-a2968789ae0d
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Fix verified: cut
  to documented 13.5x24.5 ft, west gable entrance, 2-bay eaves/rear, small rear chimney, stone skirt/piers,
  box cornice, standing-seam roof colour. Still held: entrance door renders as garbled red triangles,
  piers chunky, model sits inside oversize assumptive footprint.'
lon: -72.9836811
lat: 42.961549125
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000337.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000337.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000337
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Fix verified:
    cut to documented 13.5x24.5 ft, west gable entrance, 2-bay eaves/rear, small rear chimney, stone skirt/piers,
    box cornice, standing-seam roof colour. Still held: entrance door renders as garbled red triangles,
    piers chunky, model sits inside oversize assumptive footprint.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-b)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
footprint_problem: assumptive nearest 34m in forest clearing; footprint larger than 13.5x24.5ft, modelled
  within outline flagged
sculpt: sculpt.py
anchor:
  lon: -72.9836811
  lat: 42.961549125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003b3d4a80f53e52c0e9bbb612157b454011ecaea2f53e52c0de5bec51137b454083dbdac2f33e52c038031203137b4540ad2c76a0f33e52c0aea305c3147b45403b3d4a80f53e52c0e9bbb612157b4540
  bbox:
  - -72.9837424
  - 42.9615177
  - -72.9836198
  - 42.9615806
publishable: false
---

# 92000337 — District No. 1 Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- District No.1 Schoolhouse Somerset: 1-story 2x2-bay clapboard vernacular 13.5x24.5ft, standing-seam metal gable roof box cornice, west gable entrance, 2/2 sash north/south, stone skirt/piers, rear ridge chimney.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen c22e021b score 6.5, dist 33.5m, area 56m2; evidence []. Rejected neighbours: 3198c246 (0, 274m), 13b9268c (0, 294m). Anchor = footprint ring vertex-mean (-72.9836811, 42.961549125), never
the NRHP point ([-72.98344069299998, 42.96124945300005]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive nearest 34m in forest clearing; footprint larger than 13.5x24.5ft, modelled within outline flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 174°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   1 front bays, 2 side bays, window bands [(1.0, 2.7)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.55, 0.57, 0.58];
   eave 3.4 m, roof ridge 5.8 m, overall 5.8 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.9, HELD): Block is oversize at 9.4x6.0 m vs documented 13.5x24.5 ft (4.1x7.5 m); bays are swapped (2 on the entrance gable, 1 on sides vs west entrance, 2-bay north/south and 2-bay rear), the door is centred, and the rear stove chimney is an oversized black stack near the front ridge.

Fix applied: Schoolhouse cut to documented 13.5x24.5 ft (4.1x7.5 m) centred in the oversize outline; bays corrected (single offset west gable entrance with small square panel, 2-bay north/south eaves, 2-bay rear), door no longer centred on a long side; small rear ridge chimney replacing the oversized front stack, stone skirt/piers and box cornice added.
