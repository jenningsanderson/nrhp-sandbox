---
nrhp_ref: '82001708'
name: Guilford Center Meetinghouse
state: vermont
county: Windham
city: Guilford
address: Guilford Center Rd.
gers_id: 509c8c8b-0d38-4656-9cb5-e1c6f0f840c2
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Fix verified: temple
  inset from bounding box to 14x9.2 m, pedimented twin-door pavilion, two-stage crenelated pinnacled engaged
  tower. Still held: only 2 of 3 side bays legible in render, twin doors garbled, pointed-arch louver
  sash not readable, assumptive-nearest 27 m identity.'
lon: -72.62462256111111
lat: 42.791928444444444
eave_height_m: 5.4
total_height_m: 14.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001708.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001708.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001708
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Fix verified:
    temple inset from bounding box to 14x9.2 m, pedimented twin-door pavilion, two-stage crenelated pinnacled
    engaged tower. Still held: only 2 of 3 side bays legible in render, twin doors garbled, pointed-arch
    louver sash not readable, assumptive-nearest 27 m identity.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-b)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 2.5
footprint_problem: assumptive nearest 27m; Grange Hall footprint to north rejected as separate listed
  building
sculpt: sculpt.py
anchor:
  lon: -72.62462256111111
  lat: 42.791928444444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001300000099f7938cf72752c00cdea1725d6545401059a489f72752c01ccd91955f65454075d65d8ff82752c070cbec985f654540e016878ef82752c06a7e463360654540b0eb72a5f92752c0bd7ca1366065454045ab49a6f92752c0db3928bc5f654540df837c75fa2752c09978acbe5f654540d3629577fa2752c0ca0281295e6545409184d8f4fb2752c04780892e5e6545408563f1f6fb2752c01e0714a05c654540c17e3e80fb2752c0f487669e5c6545407fbdc282fb2752c0076f59cf5a6545409ec20078fa2752c0b470fecb5a65454080643a74fa2752c041953f845d654540da6a20a7f92752c08356bb815d654540a4ca8ba7f92752c09509641b5d65454081f7448df82752c0410b09185d654540ec376e8cf82752c05fdcfc755d65454099f7938cf72752c00cdea1725d654540
  bbox:
  - -72.6247537
  - 42.7918334
  - -72.6244835
  - 42.7919987
publishable: false
---

# 82001708 — Guilford Center Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- 1837 Guilford Center Meetinghouse: 1-story Greek/Gothic Revival clapboard temple, slate gable roof, 4-bay east front 3-bay sides, 2-bay pedimented entrance pavilion twin doorways, 20/20 sash pointed-arch louver screens, crenelated engaged 2-stage bell tower.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 509c8c8b score 13.2, dist 26.8m, area 196m2; evidence []. Rejected neighbours: 1f505f32 (2, 38m), 7ee3a321 (0, 209m). Anchor = footprint ring vertex-mean (-72.62462256111111, 42.791928444444444), never
the NRHP point ([-72.62507625199999, 42.79197468400008]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive nearest 27m; Grange Hall footprint to north rejected as separate listed building.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 31°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   4 front bays, 3 side bays, window bands [(1.2, 4.4)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.32, 0.34, 0.38];
   eave 5.4 m, roof ridge 9.0 m, overall 14.4 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.5, HELD): Full bounding-box walls (25.3x14.3 m, 1.85x the 195 m2 footprint) make a far larger, deeper temple than documented; bays are swapped (3 front, 4 side vs 4-bay east front/3-bay sides), the pedimented twin-door entrance pavilion is a flat-roofed railed porch, and the crenelated engaged two-stage tower is a plain box with pyramid cap.

Fix applied: Temple inset from the full 25.3x14.3 m bounding box to a 14x9.2 m block inside the footprint outline; bays corrected to 4-bay east front / 3-bay sides with pointed-arch sash; entrance pavilion rebuilt as a pedimented 2-bay pavilion with twin doorways and columns (flat railed porch removed); engaged tower rebuilt in two crenelated, pinnacled stages replacing the plain box with pyramid cap.
