---
nrhp_ref: '73000194'
name: Williston Congregational Church
state: vermont
county: Chittenden
city: Williston
address: Center of Williston Village on VT 2
gers_id: c007b90e-95ad-4dcb-b182-7f6869ee3c26
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Tiered steeple
  (rectangular + octagonal tiers, dome/finial), brick nave, chimney and tall Gothic windows now read vs
  stage-3 pyramid cone, no regression; still held: steeple tiers are cream/plain, Gothic glazing renders
  as X-shards, front double door/fanlight is a messy fragment.'
lon: -73.072711325
lat: 44.438810675
eave_height_m: 5.8
total_height_m: 15.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000194.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000194.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000194
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 4
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Tiered steeple
    (rectangular + octagonal tiers, dome/finial), brick nave, chimney and tall Gothic windows now read
    vs stage-3 pyramid cone, no regression; still held: steeple tiers are cream/plain, Gothic glazing
    renders as X-shards, front double door/fanlight is a messy fragment.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3
  - 3.5
  - 4
footprint_problem: none; point-in footprint
sculpt: sculpt.py
anchor:
  lon: -73.072711325
  lat: 44.438810675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000828bba7ba54452c0e97fb9162d3846401587d805a84452c048f883262e384640d93add1ea94452c09e222ccf28384640109f2a95a64452c0aaea8abe27384640828bba7ba54452c0e97fb9162d384640
  bbox:
  - -73.0728223
  - 44.4387129
  - -73.0726003
  - 44.4389084
publishable: false
---

# 73000194 — Williston Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- 1832 Williston Congregational Church, 1-story brick Gothic/Greek Revival, red stone foundation, large Gothic windows 3/side 2 front flanking double door, slate gable roof, 3-tier steeple rectangular + 2 octagonal, dome/finial.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen c007b90e score 90.0, dist 0.0m, area 243m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 9eeee8ae (19, 21m), 6c7a521a (14, 68m). Anchor = footprint ring vertex-mean (-73.072711325, 44.438810675), never
the NRHP point ([-73.07266316399995, 44.43884775600003]). Identity: confident.
Footprint problem: none; point-in footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 74°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 3 side bays, window bands [(1.2, 4.8)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.32, 0.34, 0.38];
   eave 5.8 m, roof ridge 10.8 m, overall 15.7 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.0/5** (massing_roof 3, openings_bays 2.5, features 2, materials_color 3.5, footprint_fit 4). Identity: confident (score 90.0, point-in, 242.7m2).
Largest discrepancy: Brick gable nave reads, but 3-tier steeple (rectangular + 2 octagonal, dome/finial) collapses to a dark pyramid cone; tall Gothic windows are sparse solid-cream shapes, front double door/fanlight and chimney barely read.

Stage-5 changes, addressing that discrepancy first: 3-tier steeple rebuilt (rectangular tier + two octagonal tiers + dome/finial, replacing the dark pyramid cone); tall Gothic windows are dark glass in light trim (3/side, 2 front), front double door with fanlight/sidelights, brick chimney. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 022e05d50158a4d271f459a9927498b6) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
