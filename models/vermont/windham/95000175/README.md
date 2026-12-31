---
nrhp_ref: '95000175'
name: Crawford, Theophilus, House
state: vermont
county: Windham
city: Putney
address: SW side Hickory Ridge Rd., about 2 mi. N of Putney
gers_id: 389b5551-9057-4040-82f7-72bcd6705978
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Fix verified: brick
  main block and wood rear ell separated, rect sash under blind arches, entrance ensemble/Palladian window,
  five brick chimneys. Still held: chimneys appear detached/floating in render, front entrance/Palladian
  detail garbled, ell oversized blank cream mass, reassigned identity.'
lon: -72.53599630000001
lat: 42.99943674166667
eave_height_m: 6.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000175.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000175.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000175
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Fix verified:
    brick main block and wood rear ell separated, rect sash under blind arches, entrance ensemble/Palladian
    window, five brick chimneys. Still held: chimneys appear detached/floating in render, front entrance/Palladian
    detail garbled, ell oversized blank cream mass, reassigned identity.'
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
footprint_problem: polygon candidate chosen by main+ell size; cottage/barn candidates rejected, NRHP point
  offset in polygon
sculpt: sculpt.py
anchor:
  lon: -72.53599630000001
  lat: 42.99943674166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000005cbbfe6e4b2252c0c3fd367aeb7f4540868263e04a2252c0697eeb79ed7f4540f6bb0bef4d2252c02c184b47ef7f454037ab99104e2252c0200e6d5bef7f4540a835cd3b4e2252c091819774ef7f454073ac414e4e2252c0203c7f7fef7f4540aeade98b4e2252c0206a91a3ef7f45405562e8224f2252c039fa4e82ed7f45409c42f8614e2252c0d434de0ced7f454043f7f6f84e2252c01d4938e3ea7f454008f9eaf44d2252c07694394cea7f4540a90a57514d2252c06f6f6d97ec7f45405cbbfe6e4b2252c0c3fd367aeb7f4540
  bbox:
  - -72.5360801
  - 42.9993377
  - -72.5358201
  - 42.9995007
publishable: false
---

# 95000175 — Crawford, Theophilus, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- Theophilus Crawford House: 2-story Federal brick main block 45x35ft 5x4 bays Flemish/American bond, asphalt hip roof five brick chimneys, central entrance pilasters/sidelights/fanlight Palladian window, blind arches, wood rear ell gable roof, related cottage separate.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 389b5551 score 30.0, dist 101.6m, area 192m2; evidence ['polygon-overlap 1.00']. Rejected neighbours: bed1d1eb (30, 175m), 19b9c6f8 (30, 122m). Anchor = footprint ring vertex-mean (-72.53599630000001, 42.99943674166667), never
the NRHP point ([-72.53687699212942, 42.99865905665261]). Identity: reassigned (see footprint problem).
Footprint problem: polygon candidate chosen by main+ell size; cottage/barn candidates rejected, NRHP point offset in polygon.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 158°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 4 side bays, window bands [(1.0, 2.9), (4.1, 6.0)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.25, 0.25, 0.27];
   eave 6.8 m, roof ridge 10.0 m, overall 10.0 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.6, HELD): Main block plus wood rear ell are filled to a single brick 19.7x15.7 m hip-roof rectangle (bounding box 1.62x footprint; documented main block 45x35 ft); all windows are arched, the central entrance pilasters/sidelights/fanlight and Palladian window are absent, and three white chimneys replace five brick chimneys.

Fix applied: Main block and wood rear ell separated instead of a filled brick hip-roof rectangle: documented 45 ft 5x4-bay brick main block with hip roof, rect sash under blind semielliptical arches (all-arched windows removed), central entrance ensemble with pilasters/sidelights/fanlight and Palladian window above, five brick chimneys replacing three white ones; lower wood ell with recessed porch.
