---
nrhp_ref: '100008221'
name: Broad Brook Grange Hall
state: vermont
county: Windham
city: Guilford
address: 3940 Guilford Center Rd.
gers_id: d76cf225-b6d5-4a1b-82f2-676a706aa2f2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Footprint-exact
  hall with regularized 5-bay front, tall auditorium windows, centered double door with pedimented porch/steps,
  gable disc, corner boards/bracketed cornice and conjectural green removed. Still held: nomination PDFs
  not digitized, so Queen Anne ornament/dormers/entrance treatment remain inferred rather than documented,
  and rear elevation is largely blank.'
lon: -72.62453565
lat: 42.793697699999996
eave_height_m: 7.4
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008221.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008221.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008221
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Footprint-exact
    hall with regularized 5-bay front, tall auditorium windows, centered double door with pedimented porch/steps,
    gable disc, corner boards/bracketed cornice and conjectural green removed. Still held: nomination
    PDFs not digitized, so Queen Anne ornament/dormers/entrance treatment remain inferred rather than
    documented, and rear elevation is largely blank.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-a)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.5
footprint_problem: none; point-in footprint
sculpt: sculpt.py
anchor:
  lon: -72.62453565
  lat: 42.793697699999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c3d89d49f62752c0360eab2e96654540c3d89d49f62752c0db5a1597996545400f1f227ffa2752c0db5a1597996545400f1f227ffa2752c0360eab2e96654540c3d89d49f62752c0360eab2e96654540
  bbox:
  - -72.6246641
  - 42.7936457
  - -72.6244072
  - 42.7937497
publishable: false
---

# 100008221 — Broad Brook Grange Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- 1896 Broad Brook Grange Hall, Queen Anne, 2-story hall with second-floor auditorium/theater curtains, community center since 2018. Nomination PDFs not digitized; published marker/summary used, form from footprint+height.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen d76cf225 score 90.0, dist 0.0m, area 243m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: f2fbcd79 (0, 269m), 01e3de1a (0, 297m). Anchor = footprint ring vertex-mean (-72.62453565, 42.793697699999996), never
the NRHP point ([-72.62454792999995, 42.793698032000066]). Identity: confident.
Footprint problem: none; point-in footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 0°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 4 side bays, window bands [(1.1, 3.2), (4.6, 6.7)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.32, 0.34, 0.38];
   eave 7.4 m, roof ridge 11.6 m, overall 11.6 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.8, HELD): Nomination PDFs not digitized, form inferred: 21x11.5m 2-story gable hall fits footprint exactly and porch/dormers present, but Queen Anne identity is generic - no documented ornament, auditorium window emphasis or entrance treatment is legible, windows irregular/clustered in render, green accent/foundation is conjectural.

Fix applied: Footprint-exact hall kept; openings regularized to a 5-bay front with tall second-floor auditorium windows, centered double-door entrance with pedimented porch and steps, gable disc window, corner boards and bracketed cornice; conjectural green accent/foundation removed (cream trim). Ornament beyond this remains undocumented/inferred.
