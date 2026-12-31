---
nrhp_ref: '06001232'
name: Estey Organ Company Factory (Boundary Increase)
state: vermont
county: Windham
city: Brattleboro
address: 68 Birge St.
gers_id: 1d1ae214-23ce-48b6-828b-cc5d17e00136
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; U-plan restored
  as front block/west leg/raised east wing flat-roof masses with loading platform, pent roof on columns
  and regular window bands. Still held: window bands are sparse rather than the documented near-uninterrupted
  6/6 bands on all facades, east wing shows a spurious third window tier, long front-block wall is blank,
  and footprint remains split into fragments.'
lon: -72.56545173571429
lat: 42.84835869285714
eave_height_m: 7.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001232.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001232.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001232
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; U-plan restored
    as front block/west leg/raised east wing flat-roof masses with loading platform, pent roof on columns
    and regular window bands. Still held: window bands are sparse rather than the documented near-uninterrupted
    6/6 bands on all facades, east wing shows a spurious third window tier, long front-block wall is blank,
    and footprint remains split into fragments.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-a)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.0
  - 3.0
  - 2.5
footprint_problem: footprint split into U-plan fragments; modelled largest front block only, wings are
  separate footprints not modelled
sculpt: sculpt.py
anchor:
  lon: -72.56545173571429
  lat: 42.84835869285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000005af047f62d2452c0e2372adc976c4540adeb06c02e2452c058d81d9c996c4540650bf7802f2452c01d3636e0986c4540a0de8c9a2f2452c0a6194119996c4540a63c049f302452c01118eb1b986c45408ecc237f302452c012bcc6d3976c4540b19f6a99312452c06045a1c0966c4540cf143aaf312452c0ad6c1ff2966c45406372b4f4322452c0e98a08b5956c45400a890f47322452c00d0bff33946c45404c080c48312452c0258f4c2c956c4540823573ed302452c09cf3f862946c4540adbdf49b2e2452c09bd31ba4966c454047c7d5c82e2452c071dea40e976c45405af047f62d2452c0e2372adc976c4540
  bbox:
  - -72.5656101
  - 42.8482728
  - -72.5653053
  - 42.8484378
publishable: false
---

# 06001232 — Estey Organ Company Factory (Boundary Increase)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- 1936 Daly Brothers Shoe Co. building (Estey boundary increase): U-plan 2-story post-and-beam wood frame clapboard, flat roof, bands of 6/6 windows, 2-story front/west blocks + east wing raised 1950, loading platform, pent roof. Photos PDF not digitized.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 1d1ae214 score 33.1, dist 6.9m, area 198m2; evidence ['dist 6.9m']. Rejected neighbours: de3da5b3 (26, 14m), 794861ba (23, 17m). Anchor = footprint ring vertex-mean (-72.56545173571429, 42.84835869285714), never
the NRHP point ([-72.56531660599995, 42.84828673900006]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: footprint split into U-plan fragments; modelled largest front block only, wings are separate footprints not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 34°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   8 front bays, 4 side bays, window bands [(1.1, 3.1), (4.4, 6.5)].
3. Materials/refinement: clapboard texture, wall [0.9, 0.86, 0.76], roof [0.25, 0.25, 0.27];
   eave 7.2 m, roof ridge 7.9 m, overall 7.9 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.3, HELD): Photos not digitized: only the largest front fragment modelled as a plain 2-story flat-roof box; U-plan, west block and raised east wing, loading platform and pent roof absent, so the boundary-increase factory complex reads as a generic warehouse despite regular 6/6-style window bands; footprint split into fragments.

Fix applied: U-plan restored within the footprint outline: long front block, west leg and raised east wing as separate flat-roof masses with parapets, loading platform with pent roof on columns in the U court, regular 6/6 window bands on all exposed faces.
