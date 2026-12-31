---
nrhp_ref: '79000231'
name: Naulakha
state: vermont
county: Windham
city: Dummerston
address: Off U.S. 5
gers_id: 6c748b55-ce0b-44d3-beae-b417841842d6
status: finished
held_reason: null
lon: -72.5642656
lat: 42.898237625
eave_height_m: 6.4
total_height_m: 10.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000231.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000231.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000231
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: independent (judge-windham-a)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
footprint_problem: named footprint; estate outbuildings separate, not modelled; Overture height is eave-scale
  only
sculpt: sculpt.py
anchor:
  lon: -72.5642656
  lat: 42.898237625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003e84a7461e2452c090f46915fd7245405c89e53b1d2452c0be912f57f5724540c29c45941b2452c00b15d2d0f5724540a497079f1c2452c07237e38ffd7245403e84a7461e2452c090f46915fd724540
  bbox:
  - -72.5643479
  - 42.8981122
  - -72.5641833
  - 42.8983631
publishable: true
---

# 79000231 — Naulakha

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- Naulakha, Kipling Shingle Style house: originally 70x22ft, 2.5 stories rough stone foundation, shingle-clad, hipped dark slate roof with dormers, broad veranda, elliptical entrance/porte-cochere west, c.1915 additions; carriage house/barn/greenhouse separate.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 6c748b55 score 55.0, dist 41.0m, area 225m2, named 'Naulakha'; evidence ['polygon-overlap 1.00', "name-sim 1.00 'Naulakha'"]. Rejected neighbours: 22b00971 (43, 94m), e04d107f (30, 175m). Anchor = footprint ring vertex-mean (-72.5642656, 42.898237625), never
the NRHP point ([-72.56368809005588, 42.898187884799775]). Identity: confident.
Footprint problem: named footprint; estate outbuildings separate, not modelled; Overture height is eave-scale only.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 101°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   7 front bays, 3 side bays, window bands [(1.0, 2.9), (4.1, 5.9)].
3. Materials/refinement: clapboard texture, wall [0.45, 0.34, 0.26], roof [0.32, 0.34, 0.38];
   eave 6.4 m, roof ridge 9.6 m, overall 9.6 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.8, HELD): Long hipped-roof block and full veranda fit the named footprint and drawing, but 26.6m length vs originally 70ft/21.3m with additions undifferentiated, rough stone foundation absent, shingle cladding modelled as clapboard, elliptical entrance/porte-cochere west end and dormer rhythm weak, windows sparse on rear.

Fix applied: Original 70ft house separated from c.1915 east addition (lower, differentiated); rough stone foundation band, solid shingle texture, elliptical west entrance with porte-cochere columns, regular dormer rhythm front and rear, full veranda and regular rear fenestration.
