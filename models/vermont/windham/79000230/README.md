---
nrhp_ref: '79000230'
name: Grafton Congregational Church and Chapel
state: vermont
county: Windham
city: Grafton
address: Main St.
gers_id: 55a5b0b5-a90f-44f3-bda7-a4295473a15f
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Colossal 2-story
  portico restored within footprint with recessed nave front/six tall columns/entablature/pediment, white
  clapboard bell tower with tall spire/pinnacles, twin entrances and regular 12/12 sash. Still held: spire
  reads as a squat dark cone, portico is not legible in the render azimuth, chapel is not modelled, and
  footprint is reassigned by dimensions.'
lon: -72.61101199999999
lat: 43.17326545
eave_height_m: 7.2
total_height_m: 18.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000230.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000230.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000230
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Colossal 2-story
    portico restored within footprint with recessed nave front/six tall columns/entablature/pediment,
    white clapboard bell tower with tall spire/pinnacles, twin entrances and regular 12/12 sash. Still
    held: spire reads as a squat dark cone, portico is not legible in the render azimuth, chapel is not
    modelled, and footprint is reassigned by dimensions.'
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
footprint_problem: 'reassigned by exact dimensions: 245m2/18.5x13.2m footprint = 42x61.5ft church; larger
  neighbour is chapel/other mass, not modelled'
sculpt: sculpt.py
anchor:
  lon: -72.61101199999999
  lat: 43.17326545
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a544b7031a2752c07fd5366a2a964540f3435b84182752c030fe6c9a2d964540b0766fa01b2752c05871aab5309645406277cb1f1d2752c0a74874852d964540a544b7031a2752c07fd5366a2a964540
  bbox:
  - -72.6111526
  - 43.1731694
  - -72.6108714
  - 43.1733615
publishable: false
---

# 79000230 — Grafton Congregational Church and Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- Grafton Congregational Brick Church: 2-story brick common-bond 42x61.5ft, 5-bay long sides, slate gable roof, 24ft 2-story portico with colossal columns/pediment, white clapboard bell tower/spire with pinnacles, twin entrances, 12/12 sash; chapel downhill separate.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 55a5b0b5 score 27.2, dist 12.8m, area 245m2; evidence ['dist 12.8m']. Rejected neighbours: ab7fe9ca (32, 8m), 45a5fde1 (4, 36m). Anchor = footprint ring vertex-mean (-72.61101199999999, 43.17326545), never
the NRHP point ([-72.61107989699997, 43.17347547600008]). Identity: reassigned (see footprint problem).
Footprint problem: reassigned by exact dimensions: 245m2/18.5x13.2m footprint = 42x61.5ft church; larger neighbour is chapel/other mass, not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 146°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   2 front bays, 5 side bays, window bands [(1.1, 3.6), (4.8, 6.8)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.32, 0.34, 0.38];
   eave 7.2 m, roof ridge 11.0 m, overall 17.8 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.5, HELD): Brick gable church size fits (18.8x13.1m vs 42x61.5ft) but colossal 2-story portico with pediment in photos 1/3 becomes a low slab porch, white clapboard bell tower with tall spire/pinnacles becomes a brick tower with solid cone, twin entrances and 12/12 sash not legible, chapel not modelled; reassigned by dimensions.

Fix applied: Colossal 2-story portico restored within the footprint (nave front recessed, six tall columns, entablature and pediment); white clapboard bell tower with tall spire and pinnacles replaces brick cone tower; twin entrances and regular 12/12 sash.
