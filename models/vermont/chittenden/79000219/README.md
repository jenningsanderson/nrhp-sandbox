---
nrhp_ref: '79000219'
name: Porter Screen Company
state: vermont
county: Chittenden
city: Winooski
address: 110 E. Spring St.
gers_id: 8e32ceb1-a7f4-46e7-9699-ad026b351761
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Interconnected
  mill blocks, tower, chimney and dense industrial sash fix stage-3 giant flat slab, no regression; still
  held: all-brick (novelty siding lost), block articulation/roofs coarse, identity reassigned inside 4311m2
  merged complex outline.'
lon: -73.1817031875
lat: 44.49303855625
eave_height_m: 10.5
total_height_m: 20.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000219.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000219.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000219
quality:
  verdict: HELD
  score: 2.6
  footprint_fit: 1.5
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Interconnected
    mill blocks, tower, chimney and dense industrial sash fix stage-3 giant flat slab, no regression;
    still held: all-brick (novelty siding lost), block articulation/roofs coarse, identity reassigned
    inside 4311m2 merged complex outline.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3
  - 1.5
footprint_problem: reassigned merged apartment-complex footprint at published coordinates 110 E Spring
  St (NRHP point latitude wrong); modelled main mill mass within 4311m2 merged outline, other blocks not
  separated
sculpt: sculpt.py
anchor:
  lon: -73.1817031875
  lat: 44.49303855625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000d2b30f689f4b52c038712832293f464065a9f57ea34b52c0cdd4daea283f464077007ad0a24b52c04bb1fe2a1b3f4640cb94206dad4b52c034ff9e0e1a3f4640b30d373bad4b52c001fe840e153f4640571dde18a74b52c018b0e42a163f4640dae78c83a64b52c0b71cf9cd0e3f464009b99c5c9d4b52c063601dc70f3f46402140868e9d4b52c068cf656a123f46408e4aa077994b52c03edaeed4123f46405215aea29a4b52c0754d92f8263f4640504e59f29d4b52c09f42098e263f4640c75345a79d4b52c0c4c83780233f464033970ae09c4b52c0c4c83780233f464074fc61959c4b52c0c96251c7193f4640b5fcc0559e4b52c05ec60380193f4640d2b30f689f4b52c038712832293f4640
  bbox:
  - -73.1824601
  - 44.4926393
  - -73.1812419
  - 44.4934447
publishable: false
---

# 79000219 — Porter Screen Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- Porter Screen Company mill complex, interconnected brick/timber-frame industrial buildings 2-3 stories, main mill c.280x60ft, brick building c.65x80ft, novelty siding largest block, vernacular industrial sash, now senior housing.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 8e32ceb1 score 0.0, dist 0.0m, area 4311m2; evidence ['reassigned merged apartment-complex footprint at published coordinates 110 E Spring St (NRHP point latitude wrong); modelled main mill mass within 4311m2 merged outline, other blocks not separated']. Rejected neighbours: none in top candidates. Anchor = footprint ring vertex-mean (-73.1817031875, 44.49303855625), never
the NRHP point ([-73.18644812199994, 44.33087733100007]). Identity: reassigned (see footprint problem).
Footprint problem: reassigned merged apartment-complex footprint at published coordinates 110 E Spring St (NRHP point latitude wrong); modelled main mill mass within 4311m2 merged outline, other blocks not separated.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 4°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   14 front bays, 4 side bays, window bands [(0.9, 3.4), (4.4, 6.9), (7.7, 9.3)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.25, 0.25, 0.27];
   eave 9.6 m, roof ridge 11.0 m, overall 11.0 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 1.5/5** (massing_roof 1, openings_bays 1.5, features 1, materials_color 3, footprint_fit 1). Identity: reassigned (score 0.0, 4310.9m2).
Largest discrepancy: Giant flat square slab (~100x93m extents) with edge slit windows: interconnected 2-3-story mill blocks, tower, chimney, gables and industrial sash all absent.

Stage-5 changes, addressing that discrepancy first: interconnected 2-3 story mill blocks inside the merged outline (was a ~100x93m slab): main mill with 16-bay industrial sash, end brick block, 1-story annex, square mill tower and tall chimney stack. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 16b4b6f919b43a30937c63d45543758a) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
