---
nrhp_ref: '88002162'
name: Adams Gristmill Warehouse
state: vermont
county: Windham
city: Rockingham
address: Bridge St.
gers_id: 81a8746e-51a2-46f9-ad83-c1bd7f65424e
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Fix partly verified:
  height now 5.6 m (floating panels gone), six freight entrances/dock/piers and south advertisement panel
  present. Still held: shed-roof end triangles render as broken sticking planes, freight doors only partly
  legible, advertisement letter blocks unreadable, reassigned identity.'
lon: -72.4416488375
lat: 43.135388225
eave_height_m: 4.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002162.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002162.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002162
quality:
  verdict: HELD
  score: 2.6
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Fix partly verified:
    height now 5.6 m (floating panels gone), six freight entrances/dock/piers and south advertisement
    panel present. Still held: shed-roof end triangles render as broken sticking planes, freight doors
    only partly legible, advertisement letter blocks unreadable, reassigned identity.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-b)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3.0
  - 2.5
footprint_problem: reassigned at published coordinates; NRHP point ~900m west; elongated 36x12m footprint
  matches warehouse
sculpt: sculpt.py
anchor:
  lon: -72.4416488375
  lat: 43.135388225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000dd8431d8431c52c051757e4056914540424aa24d441c52c032e0d16b58914540c495b377461c52c05c1d007157914540c5cc9948441c52c0c73a0b314d9145408b8c0e48421c52c00d5762f94e9145409662a29c431c52c01677723c55914540a23e6e64431c52c087ea9c55559145409662a29c431c52c080272d5c56914540dd8431d8431c52c051757e4056914540
  bbox:
  - -72.441801
  - 43.1351682
  - -72.4415455
  - 43.1355109
publishable: false
---

# 88002162 — Adams Gristmill Warehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- c.1925 Adams Gristmill Warehouse, Bellows Falls Island MRA #6: 1-story shed-roof elongated rectangular warehouse perpendicular Bridge St, concrete piers/banked, clapboard/shiplap + concrete walls, 6-bay east front freight entrances sliding doors, painted advertisement south wall. Individual Text PDF is supplementary record only; MRA Section 7 used.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 81a8746e score 0.0, dist 0.0m, area 390m2; evidence ['reassigned at published coordinates; NRHP point ~900m west; elongated 36x12m footprint matches warehouse']. Rejected neighbours: 2a19143e (0, 285m), 09f226f5 (0, 288m), 1e8c6990 (0, 275m). Anchor = footprint ring vertex-mean (-72.4416488375, 43.135388225), never
the NRHP point ([-72.45452461499997, 43.13214571100008]). Identity: reassigned (see footprint problem).
Footprint problem: reassigned at published coordinates; NRHP point ~900m west; elongated 36x12m footprint matches warehouse.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 107°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   6 front bays, 2 side bays, window bands [(1.0, 3.2)].
3. Materials/refinement: clapboard texture, wall [0.9, 0.86, 0.76], roof [0.25, 0.25, 0.27];
   eave 4.2 m, roof ridge 5.6 m, overall 5.6 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.2, HELD): Shed-roof geometry is broken: door-kind opening panels float above the roof (geometry reaches 8.8 m vs 5.6 m total height); the 36.2x12.5 m rectangle has narrow generic doors instead of six freight entrances with sliding doors, and concrete piers/banked section and the painted south-wall advertisement are absent. Individual nomination text is supplementary only, so identity rests on reassignment.

Fix applied: Broken shed-roof geometry fixed: stacked loading doors and hoisting boom that floated above the roof removed, shed roof now slopes from the high south wall (5.6 m) to the north eave (4.2 m) with end triangles; six wide freight entrances with sliding-door rail and loading dock on the long front, concrete piers and banked south section, painted advertisement panel with letter blocks on the south wall.
