---
nrhp_ref: 05000805
name: Robarge, John B. Duplex
state: vermont
county: Chittenden
city: Burlington
address: 58-60 N. Champlain St.
gers_id: bbf2925e-3710-46fe-96a6-b87b2ef050b1
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Fix lands: cross-gabled
  2.5-story duplex mass within shared outline, twin hip-roof porches, white clapboard. Remaining: porches
  are cream slabs, recessed side bays weak, 2/2 sash are irregular X marks, shared/merged footprint with
  neighbours and unverified anchor. No regression; huge stage-3 extrusion corrected.'
lon: -73.21675709444445
lat: 44.4841043
eave_height_m: 6.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000805.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000805.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000805
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Fix lands: cross-gabled
    2.5-story duplex mass within shared outline, twin hip-roof porches, white clapboard. Remaining: porches
    are cream slabs, recessed side bays weak, 2/2 sash are irregular X marks, shared/merged footprint
    with neighbours and unverified anchor. No regression; huge stage-3 extrusion corrected.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3
  - 2
footprint_problem: 'SHARED/MERGED: point-in 1673m2 footprint also contains 22-26 Johnson St duplex and
  neighbours; modelled main duplex mass within merged outline, anchor unverified'
sculpt: sculpt.py
anchor:
  lon: -73.21675709444445
  lat: 44.4841043
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000002f8672a2dd4d52c00b60cac0013e46404de438a6dd4d52c03469ae2e023e4640b8f0170edf4d52c058b55a16023e46409a92510adf4d52c047ee44a4013e4640cfa2772ae04d52c053f82290013e464046048827e04d52c0dc23e538013e464074ad6296e24d52c035f91c0e013e464075f51906e24d52c0fc034070f03d4640c295fd04e14d52c032bbdd81f03d464087d970fde04d52c050ee2d9bef3d464093872aa1e04d52c0f7eae3a1ef3d46402e35e785e04d52c0f2c3526eec3d464046d9113ddf4d52c0a5f8f884ec3d4640b7353344df4d52c08dca9761ed3d464036d31808dd4d52c04b372e88ed3d4640d6cadf18dd4d52c08b7ca87eef3d46403c93ecc7dc4d52c09db98784ef3d4640a1866f61dd4d52c0f31dfcc4013e46402f8672a2dd4d52c00b60cac0013e4640
  bbox:
  - -73.2169548
  - 44.4837778
  - -73.2166004
  - 44.4844416
publishable: false
---

# 05000805 — Robarge, John B. Duplex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- John B. Robarge Duplex, 2.5-story gable-front cross-gabled double house, clapboard, slate roof, twin 1-story hip-roof porches with chamfered posts/brackets, 2/2 sash, recessed side bays giving 4-bay front effect.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen bbf2925e score 90.0, dist 0.0m, area 1673m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 29b469b9 (27, 13m), cf9d82db (17, 23m). Anchor = footprint ring vertex-mean (-73.21675709444445, 44.4841043), never
the NRHP point ([-73.21692678499994, 44.48431220900005]). Identity: reassigned (see footprint problem).
Footprint problem: SHARED/MERGED: point-in 1673m2 footprint also contains 22-26 Johnson St duplex and neighbours; modelled main duplex mass within merged outline, anchor unverified.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 93°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: clapboard texture, wall [0.95, 0.94, 0.9], roof [0.3, 0.32, 0.36];
   eave 6.8 m, roof ridge 10.4 m, overall 10.4 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 1.70/5** (massing_roof 1.5, openings_bays 1.5, features 1.5, materials_color 2.5, footprint_fit 1.5).
Largest discrepancy: Shared/merged 1673m2 outline extruded as a 76m-long barn-like gable mass containing neighbours; cross-gabled 2.5-story duplex form, recessed side bays and twin hip-roof porches with chamfered posts/brackets absent (tiny slab at one end), 2/2 sash are tiny X marks, white clapboard renders beige.

Stage-5 changes, addressing that discrepancy first: Shared/merged outline no longer extruded: the duplex is modelled at documented scale within the outline (offset from its Johnson St neighbour, separation inferred and flagged, anchor unverified retained) as a cross-gabled 2.5-story double house with recessed side bays and twin hip-roof porches (chamfered-scale posts, brackets, rails); 2/2 sash widened/regularised on a 4-bay front and 4-bay sides; white clapboard palette. Neighbouring buildings in the outline are not modelled.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: reassigned/shared-merged (see footprint problem); footprint problem: SHARED/MERGED: point-in 1673m2 footprint also contains 22-26 Johnson St duplex and neighbours; modelled main duplex mass within merged outline, anchor unverified.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 a76a9808ecb6e543ceb2220f459d9ae5) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
