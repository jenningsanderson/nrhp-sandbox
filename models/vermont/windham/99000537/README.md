---
nrhp_ref: '99000537'
name: Hall, William A., House
state: vermont
county: Windham
city: Rockingham
address: 1 Hapgood St.
gers_id: d97a4714-8204-4c20-bff0-6182063baf87
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Fix verified: frame
  bounds corrected, ell/rear wing separated, central bay removed, Tuscan veranda wrapping east/south,
  twin bow windows, broken-pediment portico, twin dormers. Still held below pass mean: hip roof reads
  gabled, veranda columns/entablature thin, rear elevations blank, reassigned identity.'
lon: -72.4455604263158
lat: 43.130031047368426
eave_height_m: 7.2
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000537.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000537.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000537
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Fix verified:
    frame bounds corrected, ell/rear wing separated, central bay removed, Tuscan veranda wrapping east/south,
    twin bow windows, broken-pediment portico, twin dormers. Still held below pass mean: hip roof reads
    gabled, veranda columns/entablature thin, rear elevations blank, reassigned identity.'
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
footprint_problem: 'reassigned by size: nearest 63m2 is fragment/garage; chosen 206m2 house footprint
  22m west'
sculpt: sculpt.py
anchor:
  lon: -72.4455604263158
  lat: 43.130031047368426
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000140000005e2adb2c831c52c046425bcea5904540e1acd227831c52c0aa2fa6f4a7904540bdbc4a88831c52c0696e2af7a7904540933d9d86831c52c0a43e24d7a89045409e584c11851c52c0dffab0dea890454045550218851c52c0c9207711a69045409e6f5523851c52c0c9207711a69045406eebb82b851c52c0957549e6a2904540fd497cee841c52c000b672e5a2904540fd497cee841c52c071fb8adaa2904540695c93c9841c52c02ad9fb9ea2904540bcd0b760841c52c0005a4e9da290454028e3ce3b841c52c0a17f27d2a2904540c279820e841c52c00cc050d1a2904540c279820e841c52c0957549e6a2904540ff8062bf821c52c083386ae0a290454082035aba821c52c0c982d3cca490454093e1783e831c52c088c157cfa490454016647039831c52c046425bcea59045405e2adb2c831c52c046425bcea5904540
  bbox:
  - -72.4456281
  - 43.1299626
  - -72.445479
  - 43.1301535
publishable: false
---

# 99000537 — Hall, William A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- William A. Hall House Colonial Revival: 2.5-story hip-roof clapboard main block shallow ell + 2-story rear wing, granite foundation brick chimneys asphalt roofs, multi-bay Tuscan veranda east/south, gabled portico broken pediment, twin bow windows, dormers; garage separate.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen d97a4714 score 17.8, dist 22.2m, area 206m2; evidence ['dist 22.2m']. Rejected neighbours: 4a74f97d (35, 5m), 306ed64d (13, 27m). Anchor = footprint ring vertex-mean (-72.4455604263158, 43.130031047368426), never
the NRHP point ([-72.44520707299995, 43.13004705700007]). Identity: reassigned (see footprint problem).
Footprint problem: reassigned by size: nearest 63m2 is fragment/garage; chosen 206m2 house footprint 22m west.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 89°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 4 side bays, window bands [(1.0, 3.2), (4.4, 6.6)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.25, 0.25, 0.27];
   eave 7.2 m, roof ridge 10.8 m, overall 10.8 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 3.0, HELD): Hip roof and dormers are present but ell/rear wing are merged into a 21.1x12.0 m rectangle; the multi-bay Tuscan veranda wrapping east/south is a flat full-width slab on one side, an invented full-height central bay box protrudes, and the gabled portico with broken pediment and twin bow windows are absent.

Fix applied: Frame bounds corrected to the true footprint outline (stored bounds were negated, rotating the model 180 degrees off the footprint); ell/rear wing separated from the hip-roof main block instead of a merged rectangle, invented central bay box removed; multi-bay Tuscan veranda wrapping east and south with dentil entablature, twin two-story bow windows with triplet sash intersecting the veranda roof, gabled south portico with broken pediment, twin dormers and north tripartite bow.
