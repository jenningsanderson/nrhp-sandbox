---
nrhp_ref: '88001466'
name: Dover Town Hall
state: vermont
county: Windham
city: Dover
address: School House Rd.
gers_id: cec198c1-4538-44d8-8329-cebf42d114a6
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Fix verified: 3-bay
  front/5 deep blind pointed-arch sash, two-stage crenelated pinnacled tower with sign on tower front,
  separate rear wing, rear chimney. Still held just below pass mean: sign band tiny/illegible, side windows
  garbled, pinnacles small cones.'
lon: -72.8017505
lat: 42.94384775
eave_height_m: 4.6
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001466.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001466.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001466
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Fix verified:
    3-bay front/5 deep blind pointed-arch sash, two-stage crenelated pinnacled tower with sign on tower
    front, separate rear wing, rear chimney. Still held just below pass mean: sign band tiny/illegible,
    side windows garbled, pinnacles small cones.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-b)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
footprint_problem: matched footprint is town hall; hearse house/carriage shed separate, not modelled
sculpt: sculpt.py
anchor:
  lon: -72.8017505
  lat: 42.94384775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001e1840f8503352c0a9c29fe1cd7845400dfb3db14e3352c0eab12d03ce7845407e6e68ca4e3352c0a626c11bd27845408f8b6a11513352c035b39602d27845401e1840f8503352c0a9c29fe1cd784540
  bbox:
  - -72.801823
  - 42.943783
  - -72.801678
  - 42.943912
publishable: false
---

# 88001466 — Dover Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- 1828 Dover Town Hall/meetinghouse: 1-story 3-bay gable-front clapboard 5 bays deep, slate/asphalt gable roof, 2-stage crenelated pinnacled tower with sign, 20/20 sash blind pointed arches, c.1960 rear wing; hearse house/carriage shed separate.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen cec198c1 score 35.9, dist 4.1m, area 158m2; evidence ['dist 4.1m']. Rejected neighbours: 2a760b09 (14, 26m), 3d9e26ae (0, 277m). Anchor = footprint ring vertex-mean (-72.8017505, 42.94384775), never
the NRHP point ([-72.80187032799995, 42.943859565000025]). Identity: matched (score>=34).
Footprint problem: matched footprint is town hall; hearse house/carriage shed separate, not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 92°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 5 side bays, window bands [(1.1, 3.9)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.32, 0.34, 0.38];
   eave 4.6 m, roof ridge 8.0 m, overall 12.0 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 3.0, HELD): Bays are swapped (5 on the gable front, 3 on sides vs documented 3-bay front, 5 deep); the two-stage crenelated, pinnacled tower is a single box with pyramid cap and two arch windows, the sign band sits on a side wall, and the c.1960 rear wing and rear ridge chimney are absent.

Fix applied: Bays corrected to 3-bay gable front / 5 bays deep with blind pointed-arch sash; tower rebuilt in two crenelated, pinnacled stages with the sign band on the tower front (single box, pyramid cap and side-wall sign removed); c.1960 rear wing added as a separate lower mass and rear ridge chimney restored.
