---
nrhp_ref: '82001763'
name: Tavern on Mutton Hill
state: vermont
county: Chittenden
city: Charlotte
address: Church Hill Rd.
gers_id: a89a6bab-20e5-431a-80cd-39bc6c062919
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Brick 6-bay tavern,
  green slate roof and paired parapet end chimneys fix stage-3 cream chimneys, no regression; still held:
  fanlight entry messy, stone lintels absent, windows X-shards, assumptive match.'
lon: -73.2367635
lat: 44.324917
eave_height_m: 7.0
total_height_m: 11.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001763.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001763.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001763
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Brick 6-bay tavern,
    green slate roof and paired parapet end chimneys fix stage-3 cream chimneys, no regression; still
    held: fanlight entry messy, stone lintels absent, windows X-shards, assumptive match.'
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
footprint_problem: 'assumptive: chosen 214m2 17.5x12.2m footprint fits 6x2-bay tavern, Overture height
  2.4 erroneous; alternative 110m2 footprint north rejected by size'
sculpt: sculpt.py
anchor:
  lon: -73.2367635
  lat: 44.324917
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000db183be1254f52c0c03fa54a94294640db183be1254f52c058aa0b78992946409e98f562284f52c058aa0b78992946409e98f562284f52c0c03fa54a94294640db183be1254f52c0c03fa54a94294640
  bbox:
  - -73.23684
  - 44.324838
  - -73.236687
  - 44.324996
publishable: false
---

# 82001763 — Tavern on Mutton Hill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- Tavern on Mutton Hill, 6x2-bay 2.5-story brick Federal tavern, gable green slate diamond-pattern roof, paired end chimneys/parapets, front east asymmetrical entry, 12/12 sash, stone lintels.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen a89a6bab score 20.4, dist 19.6m, area 214m2; evidence ['dist 19.6m']. Rejected neighbours: 95091ca4 (16, 24m), 702c9ba2 (0, 240m). Anchor = footprint ring vertex-mean (-73.2367635, 44.324917), never
the NRHP point ([-73.23704162999996, 44.32509685200006]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive: chosen 214m2 17.5x12.2m footprint fits 6x2-bay tavern, Overture height 2.4 erroneous; alternative 110m2 footprint north rejected by size.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 90°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   6 front bays, 2 side bays, window bands [(1.0, 3.0), (4.2, 6.4)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.3, 0.42, 0.34];
   eave 7.0 m, roof ridge 10.8 m, overall 10.8 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.0/5** (massing_roof 3.5, openings_bays 2.5, features 2.5, materials_color 3.5, footprint_fit 3). Identity: assumptive-nearest (score 20.4, 19.6m, 214.2m2).
Largest discrepancy: Brick block with green gable roof approximates 6-bay tavern, but windows cream/X shapes, chimneys cream instead of paired parapet end chimneys, fanlight entry and stone lintels absent.

Stage-5 changes, addressing that discrepancy first: paired parapet end chimneys in brick (was cream), fanlight asymmetrical entry, stone-trim lintels, regular dark 12/12 sash; green slate diamond pattern noted, roof plain green slate. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 f194711902fc2ed080485c319826dda2) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
