---
nrhp_ref: '74000355'
name: Round Church
state: vermont
county: Chittenden
city: Richmond
address: Bridge St. and Cochran Rd.
gers_id: e2a04e31-0c1a-4b22-ba69-b96422d4f01e
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; True 16-sided drum,
  shallow cone and tiered octagonal cupola/dome/weathervane fix stage-3 square lattice cage/flat disc,
  no regression; still held: sash alternates X-shard/regular around facets, open belfry arcade barely
  reads, footprint polygon only approximated by drum.'
lon: -72.99882617894737
lat: 44.399225273684216
eave_height_m: 7.0
total_height_m: 14.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000355.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000355.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000355
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; True 16-sided
    drum, shallow cone and tiered octagonal cupola/dome/weathervane fix stage-3 square lattice cage/flat
    disc, no regression; still held: sash alternates X-shard/regular around facets, open belfry arcade
    barely reads, footprint polygon only approximated by drum.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3
  - 3.5
  - 3
footprint_problem: named 'Old Round Church' 23m, polygon overlap; 16-gon approximated as round drum/cone
  in frame bounds
sculpt: sculpt.py
anchor:
  lon: -72.99882617894737
  lat: 44.399225273684216
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000014000000ab5f4436eb3f52c0b81105e91833464034d02115eb3f52c005f1cbaa193346408eea7420eb3f52c03a8ec4701a3346408e2f9056eb3f52c08d727a281b334640bd3d63baeb3f52c004a3dcc71b3346403a5cab3dec3f52c05d305d2d1c3346408d124fd1ec3f52c00960144e1c3346404b091c64ed3f52c02174d0251c33464009e9dfe4ed3f52c021ea99b91b33464051398144ee3f52c0c3fb05161b334640923f1878ee3f52c0cf1f894d1a334640bcbec579ee3f52c08e4aa0771933464003571e49ee3f52c005af4cae18334640eba122f3ed3f52c04dbd6e1118334640e6fbf37eed3f52c08ff4b3a217334640e03ebcf8ec3f52c0838eb16e173346405d047c6dec3f52c07d89c27817334640400576ebeb3f52c07de5e6c017334640d53a1680eb3f52c0dca5684018334640ab5f4436eb3f52c0b81105e918334640
  bbox:
  - -72.9989304
  - 44.3991526
  - -72.9987233
  - 44.3993013
publishable: false
---

# 74000355 — Round Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- Round Church Richmond, 16-sided polygonal plan c.50ft diameter, 2 stories clapboard, shallow 16-sided cone wood-shingle roof, 2-tier octagonal cupola open belfry arcade/metal dome/weathervane, west main entrance, 12/12 sash 2 per side per floor.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen e2a04e31 score 68.4, dist 23.0m, area 213m2, named 'Old Round Church'; evidence ['dist 23.0m', 'polygon-overlap 1.00', "name-sim 0.86 'Old Round Church'"]. Rejected neighbours: 2a770ba5 (11, 29m), c6a88d8e (5, 35m). Anchor = footprint ring vertex-mean (-72.99882617894737, 44.399225273684216), never
the NRHP point ([-72.99916870098579, 44.399087353867806]). Identity: confident.
Footprint problem: named 'Old Round Church' 23m, polygon overlap; 16-gon approximated as round drum/cone in frame bounds.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 21°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   16 front bays, 16 side bays, window bands [(1.0, 2.9), (4.1, 6.0)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.45, 0.34, 0.26];
   eave 7.0 m, roof ridge 10.6 m, overall 15.5 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 1.8/5** (massing_roof 1.5, openings_bays 1.5, features 1.5, materials_color 2.5, footprint_fit 2). Identity: confident (score 68.4, 23.0m, 212.6m2).
Largest discrepancy: 16-sided drum is caged in a square open lattice frame with a flat brown disc roof instead of shallow cone; 2-tier octagonal cupola/open belfry/dome/weathervane is a square box with flat slab, 12/12 sash 2-per-side lost.

Stage-5 changes, addressing that discrepancy first: square lattice frame and flat disc roof removed: true 16-sided drum, shallow 16-sided cone, sash on every facet both floors, 2-tier octagonal cupola with open belfry columns, dome and weathervane. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 f8d71c6adf57b009d9b069a4eb09c1bd) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
